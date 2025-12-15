
import requests
import json

def test_nlp_endpoint():
    url = "http://127.0.0.1:8000/api/nlp-to-sql"
    payload = {
        "query": "Find users who live in New York",
        "schema_context": ""
    }
    
    try:
        print(f"Sending request to {url}...")
        response = requests.post(url, json=payload, timeout=5)
        
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
        
        if response.status_code == 200:
            return True
        else:
            return False
            
    except Exception as e:
        print(f"Request failed: {e}")
        return False

if __name__ == "__main__":
    test_nlp_endpoint()
