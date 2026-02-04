import requests
import json

OLLAMA_URL = "http://localhost:11434/api/chat"

def call_ollama(messages: str):
    r = requests.post(OLLAMA_URL, json={
        "model": "neural-chat",
        "messages": messages,
        "stream": False
    })
    return r.json()["message"]["content"]

def call_mcp(args):
    data = find_keys(args, ['request_url', 'request_body'])
    r = requests.post(data['request_url'], json=data['request_body'])
    return r.json()

def find_keys(data, target_keys):
    result = {}

    if isinstance(data, dict):
        for k, v in data.items():
            if k in target_keys:
                result[k] = v
            if isinstance(v, dict):
                result.update(find_keys(v, target_keys))

    return result

messages = [
    {"role": "system", "content": open("mcp.json").read()},
    {"role": "user", "content": "Lakukan nmap pada menggunakan tool MCP pada target 120.0.0.1 dengan scan type -sS dan ports 22,80,443" }
]
response = call_ollama(messages)

try:
    tool_call = json.loads(response)
    result = call_mcp(tool_call)
    print(result)

except json.JSONDecodeError:
    print("err")
    print(response)