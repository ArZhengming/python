import requests

url = "https://dashscope.aliyuncs.com/compatible-mode/v1/deepseek-r1"
headers = {
    "Authorization": "Bearer sk-0458060692f344a1bc984a1815b43fd7",
    "Content-Type": "application/json"
}
data = {
    "query": "什么是人工智能？"
}

response = requests.post(url, headers=headers, json=data)
print(response.json())
