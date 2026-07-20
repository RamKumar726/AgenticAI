from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.chunker import chunk_text
from app.generation.embedder import embeded_document
from app.retrieval.vector_store import vectorstore
from app.persona.persona_loader import load_persona


def ingest_pdf(file_path, collection_name):
    persona = load_persona(collection_name)
    chunks = []
    text = extract_text_from_pdf(file_path)
    chunks = chunk_text(text, chunk_size=None, overlap=None)
    embeddings = [embeded_document(chunk) for chunk in chunks]
    vectorstore.add_chunks(chunks,embeddings, collection_name, file_path)
    return {
        "status_code": 200,
        "message": "PDF Ingested successfully",
        "source": file_path,
        "persona": persona["persona_name"],
        "chunks" : len(chunks),
        "embeddings": len(embeddings)
    }
    
    