import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(r"D:\newwenjian\.env")

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

with open(r"D:\dev\practice\day2\m1.py", encoding="utf-8") as f:
    my_code = f.read()

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "你是一个严格的 Python 代码审阅者。只挑具体、可执行的问题，最多 3 条，每条一句话，不要客套。"},
        {"role": "user", "content": f"审一下这段代码，指出最值得改的 3 个地方：\n\n{my_code}"},
    ],
)

print(response.choices[0].message.content)