from app.retrieval.retriever import retrive_context
from app.generation.embedder import embeded_query
from app.generation.prompt_builder import build_prompt
from app.generation.generator import generate_answer
q = "How many leaves can a employyee have in a year?"
eq = embeded_query(q)
chunks = retrive_context(eq, 5)
print(eq)
print(chunks)
prompt = build_prompt(q, chunks)
answer = generate_answer(prompt)

print(answer)