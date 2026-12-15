import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic(
    base_url="https://openrouter.ai/api",
    api_key=os.environ.get("OPENROUTER_API_KEY"),
)
model = "openrouter/free"


def ask(prompt: str, system: str | None = None, model_name: str = model) -> str:
    kwargs = {
        "model": model_name,
        "max_tokens": 1000,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system:
        kwargs["system"] = system

    response = client.messages.create(**kwargs)
    return "".join(
        block.text for block in response.content if block.type == "text"
    )


if __name__ == "__main__":
    reply = ask(
        prompt="Explain system prompts vs. user messages in two short sentences.",
        system="Be concise and practical.",
    )
    print(reply)