import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("api_key is not set in the environment variables. Please set OPENROUTER_API_KEY in your .env file.")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt for the chatbot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

client = OpenAI(
    base_url = "https://openrouter.ai/api/v1",
    api_key = api_key,
)

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

max_iter: int = max(1,int(os.environ.get("MAX_ITER", 20)))

for _ in range(max_iter):
    response = client.chat.completions.create(
        model = os.environ.get("MODEL"), # type: ignore
        messages = messages, # type: ignore
        temperature=0,
        tools=available_functions, #type: ignore
    )

    if not response.usage:
        raise RuntimeError("Failed to get usage information. Please check your API key and model configuration.")

    message = response.choices[0].message
    messages.append(message)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    if message.tool_calls:
        for tool_call in message.tool_calls:
            if tool_call.type == "function":
                result_message = call_function(tool_call, args.verbose)
                if not result_message["content"]:
                    raise Exception("Error: Content is empty")
                messages.append(result_message)
                if args.verbose:
                    print (f"-> {result_message['content']}")
                        
    else:
        print(f"Response:\n{message.content}")
        break
else:
    print(f"Error: Hit the iteration limit ({max_iter}) without producing a final response")
    exit(1)