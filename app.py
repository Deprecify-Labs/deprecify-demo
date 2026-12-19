"""A small support bot: answers a question, streams an answer, and embeds text."""

import os

import openai
from openai import BadRequestError as InvalidRequestError, RateLimitError as Slow

openai.api_key = os.getenv("OPENAI_API_KEY")
client = openai.OpenAI(api_key=openai.api_key or os.environ.get("OPENAI_API_KEY", ""))


def ask(prompt):
    try:
        resp = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            timeout=30,
        )
    except (Slow, openai.APITimeoutError):
        return None
    except InvalidRequestError:
        raise
    message = resp.choices[0].message
    return message.content, resp.usage.total_tokens


def stream(prompt):
    chunks = client.chat.completions.create(
        model="gpt-4o", messages=[{"role": "user", "content": prompt}], stream=True
    )
    for chunk in chunks:
        yield (chunk.choices[0].delta.content or "")


def embed(text, key):
    data = client.with_options(api_key=key).embeddings.create(input=text, model="text-embedding-3-small")
    return [d.embedding for d in data.data]
