import os   
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL","gpt-6.2-astra")
ASSISTANT_NAME = os.getenv("ASSISTANT_NAME","Jarvis")

if not API_KEY:
    raise ValueError("OPENAI_API_KEY .env file mein add karo")