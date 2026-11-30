import os
from dotenv import load_dotenv

load_dotenv(".env")

api_key = os.getenv("GROQ_CODING_API")

print("Key loaded:", bool(api_key))

if not api_key:
    raise SystemExit("GROQ_CODING_API was not found in .env")

from groq import Groq

client = Groq(api_key=api_key)

models = client.models.list()

for model in models.data:
    print(model.id)
