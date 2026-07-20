from fastapi import FastAPI
from app.retrieval.retriever import retrive_context
from app.generation.embedder import embeded_query
from app.generation.prompt_builder import build_prompt
from app.generation.generator import generate_answer
from pydantic import BaseModel
from app.ingestion.ingest import ingest_pdf
from app.persona.persona_loader import load_persona
from app.retrieval.vector_store import vectorstore
from fastapi.staticfiles import StaticFiles


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

class IngestRequest(BaseModel):
    file_path: str
    collection_name : str

class DeleteIngestRequest(BaseModel):
    collection_name : str

class QueryRequest(BaseModel):
    question: str
    collection_name :  str

class QueryResponse(BaseModel):
    answer:  str


@app.post("/ingest")
def ingest(request: IngestRequest):
    return ingest_pdf(request.file_path, request.collection_name) 

@app.delete("/ingest")
def  deleted_ingest(request: DeleteIngestRequest):
    return vectorstore.delete_ingest(request.collection_name)

@app.post("/query", response_model=QueryResponse)
def query(request : QueryRequest):
    persona = load_persona(request.collection_name)
    system_prompt = persona["system_prompt"]

    context_chunks = []
    # print(request.question)
    question_embedings = embeded_query(request.question)
    # print(question_embedings)
    context_chunks = retrive_context(question_embedings, request.collection_name, top_k=5)
    # print(context_chunks)
    prompt = build_prompt(request.question,system_prompt, context_chunks)
    answer = generate_answer(prompt)
    return QueryResponse(answer=answer)

@app.get("/health")
def health():
    return {"status": "ok"}