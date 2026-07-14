import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("Api key kaha hai bhai")

client=Groq(api_key=my_api_key)

model="llama-3.3-70b-versatile"
role="user"


# structure it
from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str
    
schema=Ticket.model_json_schema()

response_format={
    "type":"json_object"
}

system_prompt=f""""
Extract the personal information from the ticket strictly based on this schema and give a json output.
{schema}
"""

message_system={
    "role":"system",
    "content": system_prompt
}
    
text="Hello, my name is Riya. I have an iphone which is not working at all. My address is pune. My email is abc@gmail.com. My number is 1234567890"
prompt=f"""
This is a customer Ticket. Extract the personal information from this.
{text}
"""
message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]

response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)

answer=response.choices[0].message.content
# print(answer)

# isko padhna kaise hai               inko pass kar sakte hai aage
import json
raw_json=answer
data_file=json.loads(raw_json)

ticket=Ticket(**data_file)

print(ticket.name)