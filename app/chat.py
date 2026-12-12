"""Multi-turn chat with the OpenAI Responses API.

Run from the project root:
    python -m app.chat
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads OPENAI_API_KEY (and OPENAI_MODEL) from .env

MODEL = os.getenv("OPENAI_MODEL", "gpt-6.2-sol")

client = OpenAI()

history = [
    {"role": "developer", "content": "You are a helpful Python coding assistant."}
]


def ask(question: str) -> str:
    """Send a user message with the full history and remember the reply."""
    history.append({"role": "user", "content": question})
    response = client.responses.create(model=MODEL, input=history)
    # Keep the complete model output so the next turn has full context
    history.extend(response.output)
    return response.output_text


if __name__ == "__main__":
    for question in [
        "What is a Python class?",
        "Explain inheritance with an example.",
    ]:
        print(f"\n>>> {question}\n")
        print(ask(question))
