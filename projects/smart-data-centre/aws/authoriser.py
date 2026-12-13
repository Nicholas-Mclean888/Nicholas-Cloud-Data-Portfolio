
import os
import hmac

def lambda_handler(event, context):
    headers = event.get("headers") or {}
    supplied_token = headers.get("authorization", "")

    expected_token = os.environ.get("AUTH_TOKEN", "")

    if not expected_token:
        return {"isAuthorized": False}

    if not supplied_token.startswith("Bearer "):
        return {"isAuthorized": False}

    supplied_token = supplied_token[len("Bearer "):]

    authorized = hmac.compare_digest(
        supplied_token,
        expected_token
    )

    return {
        "isAuthorized": authorized
    }

