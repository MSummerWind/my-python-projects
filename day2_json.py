#day2_json.py
#目标： 解析一个类似 LLM API返回的 JSON，提取字段并打印

import json

# 1. 模拟 API 返回的 JSON 字符串（和移动端拿到的响应结构类似）

raw = """
{
    "id": "chatcmpl-123",
    "model": "gpt-4o-mini",
    "choices": [
        {
            "index": 0,
            "message": {
                "role": "assistant",
                "content": "Hello, 我是一个 AI 助手。",
                "finish_reason": "stop"
            }
        }
    ],
    "usage": {
        "prompt_tokens": 10,
        "completion_tokens": 20,
        "total_tokens": 30,
        "cached_tokens": 5
    }

}
"""

# 2. 解析成 Python 字典（对应 Dart 的 jsonDecode）

data = json.loads(raw)

# 3. 取顶层字段
print("id:", data["id"])
print("model:", data.get("model", "unknown"))  # 使用 get 方法，避免 KeyError


choices = data.get("choices", [])

for i, choice in enumerate(choices):
    message = choice["message"]
    content = message.get("content","")
    print(f"choice[{i} role={message['role']} content={content}")

#5. 取usage， 处理可能缺失的情况

usage = data.get("usage",{})
total = usage.get("total_tokens", 0)
print(f"total_tokens={total}")

# 6. 简单校验： model必须存在


if "model" not in data:
    print('警告：响应里没有 model 字段')
else:
    print("校验通过：有 model 字段")


#练习A 改字段。 把 print("id:", data["id"]) 改成打印 finish_reason，从 choices[0] 里取。
finish_reason = data['choices'][0]["message"]["finish_reason"]
print(f"finish_reason:{finish_reason}")

#练习B 加字段。 在 usage 里加一个 "cached_tokens": 5，然后打印它，用 .get() 兜底。
cached_tokens = data.get("usage",{}).get("cached_tokens",0);
print(f"cached_tokens: {cached_tokens}")