import os 
from openai import OpenAI

api_key = os.environ.get("DEEPSEEK_API_KEY")

if not api_key:
    raise SystemExit("请先设置环境变量 DEEPSEEK_API_KET")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com",
    timeout=30.0,
)

#2.发起请求： messages 就是一个“对话列表”
response = client.chat.completions.create(
    model="deepseek-flash",
    messages = [
        {"role": "system","content": "你是一个简洁的助手"},
        {"role": "user","content": "用一句话解释什么是 API"},
    ],
    stream=False,
)

reply = response.choices[0].message.content

print("模型回复：",reply)

usage = response.usage

print(f"消耗：{usage.total_tokens} tokens")