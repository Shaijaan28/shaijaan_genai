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
#structure it
from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str
schema=Ticket.model_json_schema()

response_format={
    "type": "json_object"
}

system_prompt=f"""
Extract the personal infromation from the ticket strictly based on this schema and give a json output
{schema}
"""
message_system={
    "role": "system",
    "content": system_prompt
}

text="Hello My name is Shaijaan. I have an iphone which is not working at all. My address is Dhanbad. My Contact no. is 9334594169. My email id is shaijaanrauf@gmail.com"

prompt=f"""
This is a customer ticket. Please extract the personal information from this.
{text}
"""



message={
    "role" : role,
    "content" : prompt
}

messages=[message_system, message]

#temperature by default is 0 meaning safe
response= client.chat.completions.create(model=model, messages=messages,response_format=response_format, temperature=2)
# print(response)

print("################")

answer=response.choices[0].message.content
print(answer)

#isko padhte kaise hai
import json
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)