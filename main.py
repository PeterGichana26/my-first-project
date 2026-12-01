import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()
print("API key loaded successfully:", bool(os.getenv("OPENAI_API_KEY")))
