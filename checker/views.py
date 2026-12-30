"""Views for the bulk CIN & LLPIN Checker."""

import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie

from .constants import MAX_LINES
from .parser import validate_bulk


@ensure_csrf_cookie
def index(request):
    """Render the single-page bulk checker UI."""
    return render(request, "checker/index.html", {"max_lines": MAX_LINES})


def check_bulk_api(request):
    """Validate newline-separated CINs and LLPINs and return JSON results."""
    if request.method != "POST":
        response = JsonResponse(
            {"error": f"Method {request.method} not allowed. Send a POST request with JSON."},
            status=405,
        )
        response["Allow"] = "POST"
        return response

    try:
        raw_body = request.body.decode("utf-8")
    except UnicodeDecodeError:
        return JsonResponse(
            {"error": "Request body must be valid UTF-8 encoded JSON."},
            status=400,
        )

    if not raw_body.strip():
        return JsonResponse(
            {"error": "Request body is empty. Expected JSON object: {\"input\": \"...\"}."},
            status=400,
        )

    try:
        payload = json.loads(raw_body)
    except json.JSONDecodeError as exc:
        return JsonResponse(
            {"error": f"Malformed JSON payload: {exc.msg} (line {exc.lineno}, column {exc.colno})."},
            status=400,
        )

    if not isinstance(payload, dict) or not isinstance(payload.get("input"), str):
        return JsonResponse(
            {"error": "Invalid JSON shape. Expected an object with a string 'input' field."},
            status=400,
        )

    try:
        data = validate_bulk(payload["input"])
    except ValueError as exc:
        return JsonResponse({"error": str(exc)}, status=400)

    return JsonResponse(data, status=200)
