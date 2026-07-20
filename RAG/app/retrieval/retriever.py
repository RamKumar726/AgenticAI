from app.retrieval.vector_store import vectorstore
from app.config import settings

def retrive_context(query_embeddings, collection_name ,top_k):
    top_k = top_k or settings.TOP_K
    return vectorstore.query(query_embeddings, collection_name, top_k=top_k)