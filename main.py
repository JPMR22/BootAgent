import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("api_key is not set in the environment variables. Please set OPENROUTER_API_KEY in your .env file.")

client = OpenAI(
    base_url = "https://openrouter.ai/api/v1",
    api_key = api_key,
)

response = client.chat.completions.create(
    model = os.environ.get("MODEL"),
    messages = [
        {
            "role": "user",
            "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
        }
    ],
)

print(response.choices[0].message.content)