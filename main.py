
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

SYSTEM_PROMPT = '''
你是一个 AI 编码 Agent。
你的任务是：
1. 分析代码
2. 提供重构建议
3. 修复 Bug
4. 生成高质量 Python 代码
'''

def chat():
    print("Claude Code + Qwen Agent")
    print("输入 exit 退出\n")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    while True:
        user_input = input("你: ")

        if user_input.lower() == "exit":
            break

        messages.append({
            "role": "user",
            "content": user_input
        })

        response = client.chat.completions.create(
            model="qwen-max",
            messages=messages,
            temperature=0.7
        )

        assistant_reply = response.choices[0].message.content

        messages.append({
            "role": "assistant",
            "content": assistant_reply
        })

        print("\nAgent:", assistant_reply)
        print("-" * 50)

if __name__ == "__main__":
    chat()
