
import requests
import json

try:
    resp = requests.get("http://localhost:8000/api/debug-config", timeout=2)
    print(json.dumps(resp.json(), indent=2))
except Exception as e:
    print(e)
