from .vectordb_handler import VectorDBHandler
from .text_splitter import TextSplitter
import logging
import os

logger = logging.getLogger('load_data_in_vectordb')

class load_into_vectordb:
    def __init__(self):
        self.load_text_file("sample")

    def load_text_file(self, filename: str):
                    
        # Get the directory this script is in
        base_dir = os.path.dirname(__file__)
        file_path = os.path.join(base_dir, f"{filename}.txt")

        # Safely open the file
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        logger.info("Starting vector DB test...")

        try:
            splitter = TextSplitter(chunk_size=100)
            chunks = splitter.split_text(content)
            # print("Chunks:", chunks)


            vdb = VectorDBHandler(model_name="local")

            # vdb.add_documents(docs)
            vdb.add_documents(chunks)

            
        except Exception as e:
            logger.error(f"Vector DB Data load failed, Exception : {e}", exc_info=True)

