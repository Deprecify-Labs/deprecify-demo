"""A small support bot: answers a question, streams an answer, and embeds text."""

import os

import openai
from openai.error import InvalidRequestError, RateLimitError as Slow

openai.api_key = os.getenv("OPENAI_API_KEY")


def ask(prompt):
    try:
        resp = openai.ChatCompletion.create(
            model="gpt-6-luna",
            messages=[{"role": "user", "content": prompt}],
            request_timeout=30,
        )
    except (Slow, openai.error.Timeout):
        return None
    except InvalidRequestError:
        raise
    message = resp["choices"][0]["message"]
    return message["content"], resp["usage"]["total_tokens"]


def stream(prompt):
    chunks = openai.ChatCompletion.create(
        model="gpt-6-luna", messages=[{"role": "user", "content": prompt}], stream=True
    )
    for chunk in chunks:
        yield chunk["choices"][0]["delta"].get("content", "")


def embed(text, key):
    data = openai.Embedding.create(input=text, engine="text-embedding-3-small", api_key=key)
    return [d["embedding"] for d in data["data"]]
