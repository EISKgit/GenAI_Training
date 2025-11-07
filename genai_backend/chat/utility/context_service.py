from .vectordb_handler import VectorDBHandler

#_____Context Retriever _____________________________

class ContextRetriever:
    ''' This retrieves the most relevant chunks for the user query '''
    
    def __init__(self, collection_name='local'):
        self.vdb = VectorDBHandler(collection_name=collection_name)

    def get_relevant_context(self, query, top_k=3):
        results=self.vdb.search(query,top_k=top_k)
        content_texts = [r[0] for r in results]

        return "\n\n".join(content_texts)

# __________________________________________________