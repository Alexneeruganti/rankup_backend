import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

print("Listing available models:")
try:
    # Use dir() to see what's on the model object if we hit it
    for model in client.models.list():
        print(f"Model: {model}")
except Exception as e:
    print(f"Error listing models: {e}")
