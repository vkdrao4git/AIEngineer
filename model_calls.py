import os
from dotenv import load_dotenv
load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')
if api_key:
    print(f"OpenAI API Key exists and begins {api_key[:8]}")
else:
    print("OpenAI API Key not set") 
from openai import OpenAI
client = OpenAI(api_key=api_key)
print(api_key)
for model in client.models.list().data:
    # print(model.id)
    if model.id == 'gpt-4o-mini':
        print(model.id)
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Who is Vemana?"}
        ]
        response = client.chat.completions.create(model=model.id, messages=messages)
        print(response.choices[0].message.content)