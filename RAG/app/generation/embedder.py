from openai import OpenAI
from app.config import settings

client = OpenAI(api_key=settings.GEMINI_API_KEY, base_url=settings.GEMINI_BASE_URL)

def embeded_document(text):
    response  = client.embeddings.create(
        model = settings.GEMINI_EMBEDDING_MODEL,
        input = text
    )

    embedded_text = response.data[0].embedding
    return embedded_text

def embeded_query(text):
    response  = client.embeddings.create(
        model= settings.GEMINI_EMBEDDING_MODEL,
        input=text
    )

    return response.data[0].embedding