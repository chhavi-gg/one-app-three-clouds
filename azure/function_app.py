"""Azure Functions gives you a request object and wants a response object back."""
import json

import azure.functions as func

from app import respond

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)  # Callers need a key.


@app.route(route="reading-time", methods=["POST"])
def reading_time(request: func.HttpRequest) -> func.HttpResponse:
    status, answer = respond(request.get_body())
    return func.HttpResponse(json.dumps(answer), status_code=status, mimetype="application/json")
