from sentence_transformers import SentenceTransformer
import logging


model = SentenceTransformer("all-MiniLM-L6-v2")

class EmbeddingService:

    def create_embeddings(self,chunks):
        try:
                
            embeddings = model.encode(chunks)

            return embeddings
        except Exception as e:
            logging.error("error occured while creating embeddings")
            raise e        
