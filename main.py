import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("api_key is not set in the environment variables. Please set OPENROUTER_API_KEY in your .env file.")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt for the chatbot")
args = parser.parse_args()

client = OpenAI(
    base_url = "https://openrouter.ai/api/v1",
    api_key = api_key,
)

response = client.chat.completions.create(
    model = os.environ.get("MODEL"),
    messages = [
        {
            "role": "user",
            "content": args.user_prompt
        }
    ],
)

if not response.usage:
    raise RuntimeError("Failed to get usage information. Please check your API key and model configuration.")
print(f"Prompt tokens: {response.usage.prompt_tokens}")
print(f"Response tokens: {response.usage.completion_tokens}")
print(f"Response:\n{response.choices[0].message.content}")