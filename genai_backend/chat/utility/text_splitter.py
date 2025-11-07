import re

class TextSplitter:
    def __init__(self, chunk_size = 300, overlap=50):
        self.chunk_size = chunk_size
        self.overlap=overlap


    def split_text(self, text):
        sentences = re.split(r'(?<=[.!?])\s+', text)

        chunks, current_chunk = [], ""

        for sentence in sentences:
            if not sentence.strip():
                continue  # skip empty sentences

            if len(current_chunk) + len(sentence)  <= self.chunk_size:
                current_chunk += " "  + sentence

            else:
                chunks.append(current_chunk)
                current_chunk = sentence

        # adding overlap to preserve context 
        final_chunks=[]
        for i in range(len(chunks)):
            start= max(0,i-1)
            overlap_chunck = " ".join(chunks[start:i+1])
            final_chunks.append(overlap_chunck)
        if not final_chunks:
            final_chunks = [text.strip()]  # fallback: store original text


        return final_chunks