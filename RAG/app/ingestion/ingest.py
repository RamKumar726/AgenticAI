from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.chunker import chunk_text
from app.generation.embedder import embeded_document
from app.retrieval.vector_store import vectorstore



def ingest_pdf(file_path):
    chunks = []
    text = extract_text_from_pdf(file_path)
    chunks = chunk_text(text, chunk_size=None, overlap=None)
    embeddings = [embeded_document(chunk) for chunk in chunks]
    vectorstore.add_chunks(chunks,embeddings, file_path)
    print("injected chunks: ",len(chunks))

if __name__ == "__main__":
    ingest_pdf("C:/Users/ramku/AgenticAi/RAG/data/raw_pdfs/HR Policy Handbook.pdf")
    
