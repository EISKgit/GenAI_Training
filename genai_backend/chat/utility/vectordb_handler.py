import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.http import models
from sentence_transformers import SentenceTransformer
import openai
import logging

load_dotenv()

logger = logging.getLogger('vectordb_handler')


class EmbeddingFactory:
    """Choose embedding model dynamically"""

    @staticmethod
    def get_model(model_name="local"):
        if model_name == 'openai':
            def embed(texts):
                response=openai.embeddings.create(
                    model="text-embedding-3-small",
                    input=texts
                )
                return [d.embedding for d in response.data]
            return embed
        elif model_name == "local":
            model = SentenceTransformer("all-MiniLM-L6-v2")
            return lambda texts: model.encode(texts).tolist()
        else:
            raise ValueError(f"Unknown embedding model: {model_name}")
        


class VectorDBHandler:
    def __init__(self, host="localhost", port=6333, collection_name="local",model_name="local"):

        load_dotenv()
        qdrant_url = os.getenv("QDRANT_URL")
        qdrant_api_key = os.getenv("QDRANT_API_KEY")

        self.client = QdrantClient(
            url=qdrant_url, 
            api_key=qdrant_api_key,
        )
        self.collection_name = collection_name
        self.embed = EmbeddingFactory.get_model(model_name)  # embedding model
       

        logger.info(f"{self.client.get_collections()}")
        

        # create collection if not exists
        self.client.recreate_collection(
            collection_name=self.collection_name,
            vectors_config=models.VectorParams(size = 384, distance=models.Distance.COSINE),
        )
        logger.info("Vector DB connected successfully.")
        
    
    def add_documents(self,docs):
        """
        docs: list of text strings
        """

        embeddings = self.embed(docs)
        payload=[{"text":d} for d in docs]

        self.client.upsert(
            collection_name=self.collection_name,
            points=models.Batch(
                ids=list(range(len(docs))),
                vectors=embeddings,
                payloads=payload,
            ),
        )

        logger.info(f"Added {len(docs)} documents to collection '{self.collection_name}'.")

    def search(self, query, top_k=3):
        query_vector = self.embed(query)
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=top_k,
        )

        return  [(res.payload["text"], res.score)for res in results]