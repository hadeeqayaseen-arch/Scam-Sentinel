import requests
import json

url = "http://localhost:8080/api/v1/scan"
payload = {
    "input_type": "sms_text",
    "raw_content": "URGENT: Your Shopee account has been temporarily disabled. Please verify your details at http://shopee-my-rewards.com/verify",
    "extracted_entities": {},
    "metadata": {}
}

try:
    response = requests.post(url, json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Request failed: {e}")
