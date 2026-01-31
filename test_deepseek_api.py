import requests

# 假设这是你的DeepSeek API密钥
API_KEY = 'sk-0458060692f344a1bc984a1815b43fd7'
API_URL = 'https://dashscope.aliyuncs.com/compatible-mode/v1/models'  # 假设正确的路径是 /models

def test_deepseek_api(query):
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    data = {
        'query': query
    }
    
    # 打印请求详细信息以便调试
    print("请求URL:", API_URL)
    print("请求头:", headers)
    print("请求体:", data)
    
    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()  # 如果响应状态码不是200，会抛出异常
        
        if response.status_code == 200:
            print("API调用成功")
            print("响应数据:", response.json())
        else:
            print("API调用失败")
            print("状态码:", response.status_code)
            print("错误信息:", response.text)
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP错误: {http_err}")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"连接错误: {conn_err}")
    except requests.exceptions.Timeout as timeout_err:
        print(f"超时错误: {timeout_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"请求错误: {req_err}")

if __name__ == "__main__":
    test_query = "example search query"
    test_deepseek_api(test_query)