import os
from google import genai
from dotenv import load_dotenv
import json

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
print(f"Using API Key: {api_key[:5]}...{api_key[-5:]}")

client = genai.Client(api_key=api_key)

# Get list of models if possible
try:
    print("Attempting to list models...")
    # The new SDK might have a different way to list models, or it might not be supported easily
    # Let's try to just hit a very standard one
    pass
except Exception as e:
    print(f"List models failed: {e}")

models_to_test = [
    "gemini-1.5-flash",
    "gemini-1.5-pro",
    "gemini-2.0-flash-exp",
    "gemini-1.0-pro",
    "gemini-2.0-flash-lite"
]

results = []

for model in models_to_test:
    print(f"\nTesting model: {model}")
    try:
        response = client.models.generate_content(
            model=model,
            contents="Hello"
        )
        print(f"  SUCCESS: {response.text}")
        results.append({"model": model, "status": "SUCCESS"})
    except Exception as e:
        error_msg = str(e)
        print(f"  ERROR: {error_msg}")
        results.append({"model": model, "status": "ERROR", "message": error_msg})

with open('model_test_results.json', 'w') as f:
    json.dump(results, f, indent=2)
