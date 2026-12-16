import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
    max_retries=3,  # retries 429 (rate limit) and 5xx errors automatically
)
MODEL = os.environ["GROQ_MODEL"]


def chat(
    messages: list[dict],
    max_tokens: int = 1500,
    temperature: float = 0.3,
    reasoning_effort: str = "low",
):
    """Send a conversation. Returns (text, finish_reason, usage)."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_tokens=max_tokens,
        temperature=temperature,
        reasoning_effort=reasoning_effort,
    )
    choice = response.choices[0]
    return choice.message.content, choice.finish_reason, response.usage


def stream(
    messages: list[dict],
    max_tokens: int = 1500,
    reasoning_effort: str = "low",
):
    """Yield the answer piece by piece as it is generated."""
    chunks = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_tokens=max_tokens,
        reasoning_effort=reasoning_effort,
        stream=True,
    )
    for chunk in chunks:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content