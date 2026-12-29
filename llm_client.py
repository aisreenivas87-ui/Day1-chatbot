import os
from openai import OpenAI


def get_response(message: str) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    model = os.getenv("OPENROUTER_MODEL", "openai/gpt-oss-20b")

    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is not configured.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are ShopEase Assistant, a helpful shopping support assistant."
            },
            {"role": "user", "content": message}
        ],
    )

    return response.choices[0].message.content or ""
