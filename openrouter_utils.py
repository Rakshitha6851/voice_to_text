import os
import requests

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise RuntimeError("OPENROUTER_API_KEY not set")

HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json",
    "HTTP-Referer": "http://localhost",
    "X-Title": "Lecture Voice-to-Notes Generator"
}

def call_openrouter(prompt, model="openai/gpt-3.5-turbo", max_tokens=600):
    url = "https://openrouter.ai/api/v1/chat/completions"

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an academic assistant. "
                    "Preserve original meaning. "
                    "Do not hallucinate or add new facts."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2,
        "max_tokens": max_tokens
    }

    response = requests.post(url, headers=HEADERS, json=payload, timeout=60)

    # Helpful debug if it fails again
    if response.status_code == 401:
        raise RuntimeError(
            "401 Unauthorized: Check OPENROUTER_API_KEY, "
            "restart terminal, and verify key visibility."
        )

    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()
