import requests
import json

url = "http://127.0.0.1:5000/placement-login"

payload = json.dumps({
  "id": "admin0000",
  "password": "admin0000"
})
headers = {
  'Content-Type': 'application/json'
}

print("Testing login with: admin0000 / admin0000")
try:
    response = requests.request("POST", url, headers=headers, data=payload)
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)
except Exception as e:
    print("Error:", e)
