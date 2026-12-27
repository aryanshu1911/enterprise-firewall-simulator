import pytest
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)

ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]
DISALLOWED_ORIGIN = "http://unapproved.example"


@pytest.mark.parametrize("origin", ALLOWED_ORIGINS)
def test_cors_allows_configured_origin_on_get(origin):
    response = client.get("/health", headers={"Origin": origin})

    assert response.status_code == 200
    assert response.headers.get("access-control-allow-origin") == origin
    assert response.headers.get("access-control-allow-credentials") is None


@pytest.mark.parametrize("origin", ALLOWED_ORIGINS)
def test_cors_preflight_allows_configured_methods_and_headers(origin):
    response = client.options(
        "/api/v1/firewall/rules",
        headers={
            "Origin": origin,
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Accept, Content-Type",
        },
    )

    assert response.status_code == 200
    assert response.headers.get("access-control-allow-origin") == origin
    assert response.headers.get("access-control-allow-credentials") is None

    allow_methods = {
        method.strip()
        for method in response.headers.get("access-control-allow-methods", "").split(",")
        if method.strip()
    }
    assert allow_methods == {"GET", "POST", "DELETE", "OPTIONS"}

    allow_headers = {
        header.strip().lower()
        for header in response.headers.get("access-control-allow-headers", "").split(",")
        if header.strip()
    }
    assert {"accept", "content-type"}.issubset(allow_headers)


def test_cors_rejects_unapproved_origin_on_get():
    response = client.get("/health", headers={"Origin": DISALLOWED_ORIGIN})

    assert response.status_code == 200
    assert "access-control-allow-origin" not in response.headers


def test_cors_rejects_unapproved_origin_on_preflight():
    response = client.options(
        "/api/v1/firewall/rules",
        headers={
            "Origin": DISALLOWED_ORIGIN,
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Content-Type",
        },
    )

    assert response.status_code == 400
    assert "access-control-allow-origin" not in response.headers


def test_cors_preflight_rejects_disallowed_method():
    response = client.options(
        "/api/v1/firewall/rules",
        headers={
            "Origin": ALLOWED_ORIGINS[0],
            "Access-Control-Request-Method": "PUT",
        },
    )

    assert response.status_code == 400
    assert response.text == "Disallowed CORS method"
    allow_methods = {
        method.strip()
        for method in response.headers.get("access-control-allow-methods", "").split(",")
        if method.strip()
    }
    assert "PUT" not in allow_methods


def test_cors_preflight_rejects_disallowed_header():
    response = client.options(
        "/api/v1/firewall/rules",
        headers={
            "Origin": ALLOWED_ORIGINS[0],
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "X-Custom-Header",
        },
    )

    assert response.status_code == 400
    assert response.text == "Disallowed CORS headers"
    allow_headers = {
        header.strip().lower()
        for header in response.headers.get("access-control-allow-headers", "").split(",")
        if header.strip()
    }
    assert "x-custom-header" not in allow_headers
