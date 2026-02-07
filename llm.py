import os
import json
import requests
from prompts import SCORING_PROMPT

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
URL = "https://openrouter.ai/api/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "HTTP-Referer": "http://localhost:8501",
    "X-Title": "Behavioral Interview Simulator",
    "Content-Type": "application/json"
}

def call_llm(messages):
    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": messages,
        "temperature": 0.7
    }

    res = requests.post(URL, headers=HEADERS, json=payload)

    if res.status_code != 200:
        raise Exception(res.text)

    return res.json()["choices"][0]["message"]["content"]

def score_answer(answer):
    messages = [
        {"role": "system", "content": SCORING_PROMPT},
        {"role": "user", "content": answer}
    ]

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": messages,
        "temperature": 0
    }

    res = requests.post(URL, headers=HEADERS, json=payload)

    if res.status_code != 200:
        raise Exception(res.text)

    content = res.json()["choices"][0]["message"]["content"]

    return json.loads(content)
