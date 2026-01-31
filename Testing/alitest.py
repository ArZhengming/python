import os
import requests
from dotenv import load_dotenv

load_dotenv()

def call_deepseek(prompt):
    url = "https://dashscope.aliyuncs.com/compatible-mode/v1"  # 需替换为实际地址
    headers = {
        "Authorization": f"Bearer {os.getenv('sk-0458060692f344a1bc984a1815b43fd7')}",
        "Content-Type": "application/json"
    }
    data = {
        "prompt": prompt,
        "max_tokens": 200
    }

    try:
        response = requests.post(url, json=data, headers=headers)
        response.raise_for_status()
        return response.json()['choices'][0]['text']
    except Exception as e:
        return f"Error: {str(e)}"

# 测试调用
print(call_deepseek("用Python写一个快速排序算法"))
