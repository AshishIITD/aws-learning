import json
from handler import lambda_handler


def run_tests():
    health_event = {
        "rawPath": "/health",
        "requestContext": {"http": {"method": "GET"}},
    }
    health_res = lambda_handler(health_event, None)
    assert health_res["statusCode"] == 200
    print("GET /health ->", health_res["body"])

    hello_event = {
        "rawPath": "/hello",
        "requestContext": {"http": {"method": "GET"}},
        "queryStringParameters": {"name": "Ashish"},
    }
    hello_res = lambda_handler(hello_event, None)
    assert hello_res["statusCode"] == 200
    assert "Ashish" in json.loads(hello_res["body"])["message"]
    print("GET /hello  ->", hello_res["body"])


if __name__ == "__main__":
    run_tests()
