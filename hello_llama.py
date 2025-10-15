import json
import requests

response = requests.post("http://localhost:11434/api/generate", data=json.dumps({
    "model": "llama3.2",
    "prompt": "Tell me a fun fact about llamas",
    "stream": False
}))

print(response.json())