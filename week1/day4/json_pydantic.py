import os
from dotenv import load_dotenv
from groq import Groq

# Load variables from the .env file
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY is missing")

client = Groq(api_key=my_api_key)

model = model = "openai/gpt-oss-20b"
role = "user"

## json structure to text to json 

from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema=Ticket.model_json_schema()
response_format= {
    "type":"json_object"
} 
system_prompt=f"""
extract the personal information from the ticket based on schema and output as json format
{schema}
"""
message_system={
    "role":"system",
    "content": system_prompt
}

text = "my name is bhavya, i have purchase a iphone and it stop working ,my email is 123@gmail.com,my address is jaipur and my contact no is 5511"
prompt=f""" 
this is custormer ticket. please extract the personal details from this.
{text}
"""
message={
    "role":role,
    "content":prompt
}

messages=[message_system,message]
response = client.chat.completions.create(
    model=model,
    response_format=response_format,
    messages=messages
)

# Get the main answer
answer = response.choices[0].message.content

print(answer)

import json 
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)
print(ticket.name)
print(ticket.email)
print(ticket.issue)