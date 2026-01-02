import requests

# DeepSeek API Keypip install requests
API_KEY = "sk-e81e5ff4280b4173a0804c7ca4926251"

# API 端点（DeepSeek 的聊天完成接口）
API_URL = "https://api.deepseek.com/v1/chat/completions"

def main():
    # 请求头，包含认证信息
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    # 请求体，发送一个简单的"Hello World"消息
    data = {
        "model": "deepseek-chat",  # 使用 DeepSeek 的聊天模型
        "messages": [
            {"role": "user", "content": "Hello World"}
        ],
        "max_tokens": 100  # 限制响应长度
    }
    
    try:
        # 发送 POST 请求
        response = requests.post(API_URL, headers=headers, json=data)
        
        # 检查响应状态
        if response.status_code == 200:
            result = response.json()
            # 提取并打印 AI 的回复
            print("AI 回复:", result["choices"][0]["message"]["content"])
        else:
            print(f"请求失败，状态码: {response.status_code}")
            print("错误信息:", response.text)
    except Exception as e:
        print(f"发生错误: {e}")

if __name__ == "__main__":
    main()

