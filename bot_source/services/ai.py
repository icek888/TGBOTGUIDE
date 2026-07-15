import os
from datetime import datetime

import openai

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")

client = openai.AsyncOpenAI(base_url=OPENROUTER_BASE_URL, api_key=OPENROUTER_API_KEY)


async def ask_llm(prompt: str, mode: str = "fast") -> str:
    model = "openai/gpt-4o-mini" if mode == "fast" else "anthropic/claude-3.5-sonnet"
    try:
        response = await client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "Отвечай кратко и по делу. На русском, если запрос на русском."},
                {"role": "user", "content": prompt},
            ],
            max_tokens=1500,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Ошибка LLM: {e}"
