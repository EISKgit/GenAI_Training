import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import openai
from pinecone import Pinecone, ServerlessSpec
from logging_config import setup_logger
import cohere

logger = setup_logger()


class EmbeddingFactory:
    """Choose embedding model dynamically"""

    @staticmethod
    def get_model(model_name="local"):
        if model_name == 'openai':
            def embed(texts):
                response = openai.embeddings.create(
                    model="text-embedding-3-small",
                    input=texts
                )
                return [d.embedding for d in response.data]
            return embed
        
        elif model_name == "cohere":
            co = cohere.Client(os.getenv("COHERE_API_KEY"))
            def embed(texts):
                response = co.embed(
                    texts=texts,
                    model="embed-english-v3.0"  # or "embed-multilingual-v3.0"
                )
                return response.embeddings
            return embed
        
        elif model_name == "local":
            model = SentenceTransformer("all-MiniLM-L6-v2")
            return lambda texts: model.encode(texts).tolist()
        else:
            raise ValueError(f"Unknown embedding model: {model_name}")


class VectorDBHandler:
    def __init__(self, index_name="genai_docs", model_name="local"):
        load_dotenv()
        pinecone_api_key = os.getenv("PINECONE_API_KEY")

        self.pc = Pinecone(api_key=pinecone_api_key)
        self.index_name = index_name
        self.embed = EmbeddingFactory.get_model(model_name)

        # Check if the index exists
        if self.index_name not in [idx.name for idx in self.pc.list_indexes()]:
            logger.info(f"Creating Pinecone index: {self.index_name}")
            self.pc.create_index(
                name=self.index_name,
                dimension=384,  # must match embedding size
                metric="cosine",
                spec=ServerlessSpec(
                    cloud="aws", 
                    region="us-east-1"
                ),
            )

        self.index = self.pc.Index(self.index_name)
        logger.info("Connected to Pinecone successfully.")

    def add_documents(self, docs):
        """
        docs: list of text strings
        """
        embeddings = self.embed(docs)
        vectors = [
            {
                "id": str(i),
                "values": embeddings[i],
                "metadata": {"text": docs[i]},
            }
            for i in range(len(docs))
        ]

        self.index.upsert(vectors=vectors)
        logger.info(f"Added {len(docs)} documents to index '{self.index_name}'.")

    def search(self, query, top_k=3):
        query_vector = self.embed([query])[0]
        results = self.index.query(
            vector=query_vector,
            top_k=top_k,
            include_metadata=True
        )

        return [(match["metadata"]["text"], match["score"]) for match in results["matches"]]



"""
| Functionality     | Qdrant                                | Pinecone                |
| ----------------- | ------------------------------------- | ----------------------- |
| Connect to DB     | `QdrantClient(url, api_key)`          | `Pinecone(api_key)`     |
| Create collection | `recreate_collection()`               | `create_index()`        |
| Insert data       | `client.upsert()` with `models.Batch` | `index.upsert(vectors)` |
| Query             | `client.search()`                     | `index.query()`         |
| Metadata          | `payload` dict                        | `metadata` dict         |
| Distance metric   | `models.Distance.COSINE`              | `metric="cosine"`       |

"""