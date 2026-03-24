import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

models_to_test = [
    "gemini-1.5-flash",
    "models/gemini-1.5-flash",
    "gemini-2.0-flash",
    "gemini-pro"
]

for model in models_to_test:
    print(f"Testing model: {model}")
    try:
        response = client.models.generate_content(
            model=model,
            contents="Say hi"
        )
        print(f"  SUCCESS! Response: {response.text}")
    except Exception as e:
        print(f"  ERROR: {e}")
