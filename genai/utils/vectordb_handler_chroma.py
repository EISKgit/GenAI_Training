import os
from dotenv import load_dotenv
import cohere
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from logging_config import setup_logger

logger = setup_logger()


class EmbeddingFactory:
    """Choose embedding model dynamically"""

    @staticmethod
    def get_model(model_name="local"):
        load_dotenv()

        if model_name == 'openai':
            import openai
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
                    model="embed-english-v3.0",  # or embed-multilingual-v3.0
                    input_type="search_document",
                    truncate="END"
                )
                return response.embeddings
            return embed

        elif model_name == "local":
            model = SentenceTransformer("all-MiniLM-L6-v2")
            return lambda texts: model.encode(texts).tolist()

        else:
            raise ValueError(f"Unknown embedding model: {model_name}")


class VectorDBHandler:
    def __init__(self, collection_name="genai_docs", model_name="cohere"):
        load_dotenv()

        self.embed = EmbeddingFactory.get_model(model_name)
        self.collection_name = collection_name

        # Initialize Chroma client (local persistent or in-memory)
        self.client = chromadb.Client(Settings(
            persist_directory="./chroma_storage"  # directory for persistence
        ))

        # Create or get collection
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"}  # cosine similarity
        )

        logger.info(f"Chroma collection '{self.collection_name}' ready.")


    def add_documents(self, docs):
        """
        docs: list of text strings
        """
        embeddings = self.embed(docs)
        ids = [str(i) for i in range(len(docs))]

        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=docs
        )

        logger.info(f"Added {len(docs)} documents to Chroma collection '{self.collection_name}'.")


    def search(self, query, top_k=3):
        query_embedding = self.embed([query])[0]
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        docs = results["documents"][0]
        scores = results["distances"][0]
        return list(zip(docs, scores))
