import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

if len(sys.argv) < 2:
    print("用法：python review.py <要审的文件.py>")
    sys.exit(1)

target = sys.argv[1]

if not os.path.exists(target):
    print(f"找不到文件：{target}")
    sys.exit(1)

load_dotenv(r"D:\newwenjian\.env")

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

with open(target, encoding="utf-8") as f:
    my_code = f.read()

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "你是一个严格的 Python 代码审阅者。只挑具体、可执行的问题，最多 3 条，每条一句话，不要客套。"},
        {"role": "user", "content": f"审一下这段代码，指出最值得改的 3 个地方：\n\n{my_code}"},
    ],
)

print(response.choices[0].message.content)