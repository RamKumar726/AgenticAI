import os
from dotenv import load_dotenv

load_dotenv()
class Settings:
    GEMINI_API_KEY = os.getenv("gemini_api_key")
    GEMINI_BASE_URL = os.getenv("gemini_base_url")
    GEMINI_EMBEDDING_MODEL = os.getenv("gemini_embedding_model")
    GEMINI_LLM_MODEL = os.getenv("gemini_model")


    GROQ_API_KEY = os.getenv("groq_api_key")
    GROQ_BASE_URL = os.getenv("groq_base_url")
    GROQ_LLM_MODEL = os.getenv("groq_model")

    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 100
    TOP_K = 5


    CHROMA_DB_PATH = "chroma_db"
    COLLECTION_NAME = "hr_policies"

settings = Settings()