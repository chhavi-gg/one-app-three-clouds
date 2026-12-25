"""The app itself. It knows nothing about any cloud, which is why it can run on all three."""
import json
import math
import re

LONGEST = 20_000


def reading_time(text):
    """How long a text takes to read, at 200 words a minute."""
    words = len(re.findall(r"\S+", text))
    return {"words": words, "minutes": math.ceil(words / 200)}


def respond(body):
    """Takes the raw request, returns (status, answer). Never trust what arrives."""
    try:
        text = json.loads(body)["text"]
    except (ValueError, KeyError, TypeError):
        return 400, {"error": 'Send JSON like {"text": "your words"}'}
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "text must be some words"}
    if len(text) > LONGEST:
        return 413, {"error": f"text can have at most {LONGEST} characters"}
    return 200, reading_time(text)
