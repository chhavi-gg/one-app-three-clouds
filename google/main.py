"""Cloud Run functions gives you a Flask request and wants an answer, a status and headers back."""
import functions_framework

from app import respond


@functions_framework.http
def reading_time(request):
    if request.method != "POST":
        return {"error": "Use POST"}, 405
    status, answer = respond(request.get_data())
    return answer, status
