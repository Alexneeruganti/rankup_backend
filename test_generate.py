import requests
import json

base_url = "http://localhost:5000"

def test_generate_mock_test():
    payload = {
        "faculty_id": 1,
        "title": "Test Generation",
        "duration_minutes": 60,
        "modules": [
            {"name": "Aptitude", "easy": 2, "medium": 0, "hard": 0, "coding": 0, "type": "MCQ"}
        ]
    }
    
    print(f"Sending request to {base_url}/generate-mock-test ...")
    try:
        response = requests.post(f"{base_url}/generate-mock-test", json=payload)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_generate_mock_test()
