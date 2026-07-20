import chromadb
from app.config import settings

class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.CHROMA_DB_PATH)
        # self.collection = self.client.get_or_create_collection(name=settings.COLLECTION_NAME)
    
    def add_chunks(self, chunks, embeddings,collection_name, source):
        ids = [f"{source}_{i}"for i  in range(len(chunks))]
        metadatas = [{"source" : source, "chunk_index": i} for i in range(len(chunks))]

        collection  = self.client.get_or_create_collection(name = collection_name)

        collection.add(
            ids = ids,
            documents=chunks,
            embeddings= embeddings,
            metadatas=metadatas
        )

    def query(self, query_embeding, collection_name, top_k):
        collection = self.client.get_or_create_collection(name = collection_name)
        results = collection.query(
            query_embeddings=[query_embeding],
            n_results=top_k
        )
        return results["documents"][0]
    
    def delete_ingest(self, collection_name):
        self.client.delete_collection(name = collection_name)
        return{
            "message": "collection deleted",
            "collection_name": collection_name
        }


vectorstore = VectorStore()