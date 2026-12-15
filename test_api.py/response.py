import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic(
    base_url="https://openrouter.ai/api",
    api_key=os.environ.get("OPENROUTER_API_KEY"),
)
model = "openrouter/free"

message = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "What is quantum computing? Answer in one sentence",
        }
    ],
)

print("".join(block.text for block in message.content if block.type == "text"))