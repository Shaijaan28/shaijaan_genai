import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
# from openai import OpenAI

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)

model = "qwen/qwen3.8-27b"
role="user"
prompt="Suggest a name for my food comapny "

#System
message_system={
    "role": "system",
    # "content": "You are my loving girlfriend"
    # "content": "You are my strict office colleague who is also my manager"
    "content": "You are a brand manager who suggest for my food company. name should be in one word."

}

message={
    "role" : role,
    "content" : prompt
}

messages=[message_system, message]

#temperature by default is 0 meaning safe
response= client.chat.completions.create(model=model, messages=messages, temperature=1)
# print(response)

print("################")

answer=response.choices[0].message.content
print(answer)