from vectordb_handler import VectorDBHandler
from text_splitter import TextSplitter
from logging_config import setup_logger

logger = setup_logger()

docs = [
    "Python is a versatile programming language.",
    "Django is a web framework built on Python.",
    "Generative AI involves LLMs like GPT and Claude.",
]

text = """
Machine learning is a subset of artificial intelligence that focuses on enabling systems to learn from data and improve over time without being explicitly programmed.
It is widely used in areas like image recognition, speech processing, recommendation systems, and predictive analytics.
Deep learning, a branch of machine learning, uses neural networks with many layers to understand complex patterns.
However, machine learning models require a lot of high-quality data and proper training to perform accurately.
"""

logger.info("Starting vector DB test...")

try:
    splitter = TextSplitter(chunk_size=100)
    chunks = splitter.split_text(text)
    print("Chunks:", chunks)


    vdb = VectorDBHandler(model_name="local")
    # vdb.add_documents(docs)
    vdb.add_documents(chunks)

    query = "What is artificial intelligence?"

    results = vdb.search(query)

    print("\n------------ Search Results: ---------------")
    for r in results:
        print(r)

    # print(results)
    logger.info("Vector DB test completed successfully.")
    
except Exception as e:
    logger.error(f"Vector DB test failed, Exception : {e}", exc_info=True)

