import json

import requests


MODEL_NAME = "llama3"
OLLAMA_URL = "http://localhost:11434/api/generate"
PROMPT_TEMPLATE = """
Extract information from this receipt or invoice.

Return only JSON with these fields:
- store
- date
- total
- receipt_number
- payment_method
- currency

Rules:
- date must be in YYYY-MM-DD format if possible
- total must contain only the numeric amount, like 60.00
- receipt_number should be the receipt or invoice number if present
- payment_method should be simplified, for example: Visa, Mastercard, Cash, ACH, PayPal
- currency should be a 3-letter code like USD, EUR, GBP
- if a field is missing, use null

Text:
{text}
"""


def build_prompt(text):
    return PROMPT_TEMPLATE.format(text=text)


def read_json(text):
    start = text.find("{")
    end = text.rfind("}") + 1

    if start == -1 or end == 0:
        raise ValueError("No JSON object found in response.")

    return json.loads(text[start:end])


def extract_with_ollama(text):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": build_prompt(text),
            "format": "json",
            "stream": False,
        },
    )
    response.raise_for_status()

    return read_json(response.json().get("response", ""))
