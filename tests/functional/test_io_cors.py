import pytest
from io_flask_toolkit.io_cors import CorsRouteRules
from tests.harness import io_cors_app


ALLOWED_ORIGIN = "https://allowed.com"
DISALLOWED_ORIGIN = "https://disallowed.com"


@pytest.fixture
def default_client():
    app = io_cors_app.create_app()
    return app.test_client()


@pytest.fixture
def custom_client():
    ruleset: dict[str, CorsRouteRules] = {
        r"/api/(.*)": CorsRouteRules(allowed_origins=[ALLOWED_ORIGIN])
    }

    app = io_cors_app.create_app(cors_ruleset=ruleset)
    return app.test_client()


# Generics
def generic_test_allowed_origin_get_cors_headers(test_client, expected_allowed_origin: str | None = "*"):
    resp = test_client.get("/api/data", headers={"Origin": ALLOWED_ORIGIN})

    assert resp.headers.get(
        "Access-Control-Allow-Origin") == expected_allowed_origin
    assert resp.headers.get("Access-Control-Allow-Credentials") == "false"


def generic_test_preflight_from_allowed(test_client, expected_allowed_origin: str | None = "*"):
    resp = test_client.options(
        "/api/data", headers={
            "Origin": ALLOWED_ORIGIN,
            "Access-Control-Request-Method": "PUT"
        })

    assert resp.status_code == 204
    assert resp.headers.get(
        "Access-Control-Allow-Origin") == expected_allowed_origin
    assert "PUT" in resp.headers.get("Access-Control-Allow-Methods", "")
# End

# Default CORS


def test_default_allowed_origin_get_cors_headers(default_client):
    generic_test_allowed_origin_get_cors_headers(default_client)


def test_default_preflight_from_allowed(default_client):
    generic_test_preflight_from_allowed(default_client)
# End

# Custom Cors


def test_custom_allowed_origin_get_cors_headers(custom_client):
    generic_test_allowed_origin_get_cors_headers(custom_client, ALLOWED_ORIGIN)


def test_custom_preflight_from_allowed(custom_client):
    generic_test_preflight_from_allowed(custom_client, ALLOWED_ORIGIN)


def test_custom_cors_rules_route_get_cors_headers(custom_client):
    resp = custom_client.get("/main", headers={"Origin": ALLOWED_ORIGIN})

    assert resp.headers.get("Access-Control-Allow-Origin") == None
    assert resp.headers.get("Access-Control-Allow-Credentials") == None


def test_custom_cors_route_get_cors_headers_for_origins(custom_client):
    resp_allowed = custom_client.get(
        "/api/data", headers={"Origin": ALLOWED_ORIGIN})
    resp_disallowed = custom_client.get(
        "/api/data", headers={"Origin": DISALLOWED_ORIGIN})

    assert resp_allowed.headers.get(
        "Access-Control-Allow-Origin") == ALLOWED_ORIGIN
    assert resp_disallowed.headers.get("Access-Control-Allow-Origin") == None


def test_override_rules_route_get_cors_headers(custom_client):
    resp = custom_client.get(
        "/api/override", headers={"Origin": DISALLOWED_ORIGIN})

    assert resp.headers.get("Access-Control-Allow-Origin") == "*"
# End
