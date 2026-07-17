from fastapi import FastAPI
from app.retrieval.retriever import retrive_context
from app.generation.embedder import embeded_query
from app.generation.prompt_builder import build_prompt
from app.generation.generator import generate_answer
from pydantic import BaseModel

app = FastAPI()


class Request(BaseModel):
    question: str

class Response(BaseModel):
    answer:  str
    

@app.post("/query", response_model=Response)
def query(request : Request):
    context_chunks = []
    print(request.question)
    question_embedings = embeded_query(request.question)
    print(question_embedings)
    context_chunks = retrive_context(question_embedings, top_k=5)
    print(context_chunks)
    prompt = build_prompt(request.question, context_chunks)
    answer = generate_answer(prompt)
    return Response(answer=answer)

@app.get("/health")
def health():
    return {"status": "ok"}