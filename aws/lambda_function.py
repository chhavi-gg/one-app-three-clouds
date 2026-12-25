"""AWS Lambda gives you a dictionary and wants a dictionary back."""
import base64
import json

from app import respond


def handler(event, context):
    body = event.get("body") or ""
    if event.get("isBase64Encoded"):
        body = base64.b64decode(body)
    status, answer = respond(body)
    return {"statusCode": status, "headers": {"Content-Type": "application/json"}, "body": json.dumps(answer)}
