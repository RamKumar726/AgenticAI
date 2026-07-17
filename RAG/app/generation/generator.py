from app.config import settings
from openai import OpenAI

client = OpenAI(api_key=settings.GROQ_API_KEY, base_url=settings.GROQ_BASE_URL)

def generate_answer(prompt):
    response = client.chat.completions.create(
        model= settings.GROQ_LLM_MODEL,
        messages=[{"role": "user", "content":prompt}]
    )

    return response.choices[0].message.content