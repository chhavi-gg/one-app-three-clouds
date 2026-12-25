"""Sends the same requests through all three clouds' code and expects the same answers.

Azure and Google need:  pip install azure-functions functions-framework
Without them, those two are skipped.
"""
import base64
import importlib.util
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

REQUESTS = [
    ('{"text": "one two three"}', 200, {"words": 3, "minutes": 1}),
    (json.dumps({"text": "word " * 201}), 200, {"words": 201, "minutes": 2}),
    ('{"text": "नमस्ते दुनिया"}', 200, {"words": 2, "minutes": 1}),
    ('{"text": "  "}', 400, None),
    ('{"text": 5}', 400, None),
    ('["text"]', 400, None),
    ("not json", 400, None),
    ("", 400, None),
    (json.dumps({"text": "x" * 20_001}), 413, None),
]


def installed(name):
    try:
        return importlib.util.find_spec(name) is not None
    except ModuleNotFoundError:
        return False


def load(path):
    spec = importlib.util.spec_from_file_location(path.replace("/", "_"), HERE / f"{path}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SameEverywhere(unittest.TestCase):
    def check(self, call):
        for body, status, expected in REQUESTS:
            got_status, answer = call(body)
            self.assertEqual(got_status, status, body[:40])
            self.assertEqual(answer, expected) if expected else self.assertIn("error", answer)

    def test_aws(self):
        handler = load("aws/lambda_function").handler

        def call(body, encoded=False):
            reply = handler({"body": base64.b64encode(body.encode()).decode() if encoded else body, "isBase64Encoded": encoded}, None)
            return reply["statusCode"], json.loads(reply["body"])

        self.check(call)
        self.check(lambda body: call(body, encoded=True))
        self.assertEqual(handler({}, None)["statusCode"], 400)

    @unittest.skipUnless(installed("azure.functions"), "azure-functions is not installed")
    def test_azure(self):
        import azure.functions as func
        function = load("azure/function_app").app.get_functions()[0].get_user_function()

        def call(body):
            reply = function(func.HttpRequest("POST", "/api/reading-time", body=body.encode()))
            return reply.status_code, json.loads(reply.get_body())

        self.check(call)

    @unittest.skipUnless(installed("functions_framework"), "functions-framework is not installed")
    def test_google(self):
        import functions_framework
        client = functions_framework.create_app("reading_time", str(HERE / "google" / "main.py")).test_client()

        def call(body):
            reply = client.post("/", data=body.encode())
            return reply.status_code, reply.get_json()

        self.check(call)
        self.assertEqual(client.get("/").status_code, 405)


if __name__ == "__main__":
    unittest.main()
