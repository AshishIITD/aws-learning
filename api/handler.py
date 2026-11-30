import json
import os
from datetime import datetime, timezone


def lambda_handler(event, context):
    """Sample AWS Lambda handler for API Gateway HTTP API (v2) or REST API (v1)."""
    path = event.get("rawPath") or event.get("path") or "/"
    method = (
        event.get("requestContext", {}).get("http", {}).get("method")
        or event.get("httpMethod")
        or "GET"
    )
    query = event.get("queryStringParameters") or {}
    stage = os.environ.get("STAGE", "local")

    if path == "/health" and method == "GET":
        body = {
            "status": "ok",
            "stage": stage,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        return _response(200, body)

    if path == "/hello" and method == "GET":
        name = query.get("name", "AWS Learner")
        body = {
            "message": f"Hello, {name}! Deployed via Git Flow to AWS ({stage}).",
            "stage": stage,
        }
        return _response(200, body)

    return _response(404, {"error": "Not Found", "path": path, "method": method})


def _response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }
