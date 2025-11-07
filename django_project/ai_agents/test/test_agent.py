import requests

url = "http://127.0.0.1:8000/api/agent/"
data = {"query": "Explain Java."}

response = requests.post(url, json=data)
print("------test_agent.py-------ai.agent/")
print(response.json().get("response"))
