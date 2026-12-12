import pytest
from flask import render_template_string
from tests.harness import io_csrf_app
from io_flask_toolkit.io_csrf import IoCSRF


@pytest.fixture
def app():
    app = io_csrf_app.create_app()

    with app.test_request_context():
        yield app


@pytest.fixture
def client(app):
    return app.test_client()


def test_render_token(client):
    csrf_token = IoCSRF.generate_token()
    assert render_template_string("{{ io_get_csrf_token() }}") == csrf_token


def test_plain_get(client):
    res = client.get("/page")

    assert res.status_code == 200


def test_plain_post(client):
    res = client.post("/page")

    assert res.status_code == 403


def test_post_with_csrf_token(client):
    # csrf_token = IoCSRF.generate_token()

    # workaround for session clusterf*ck during testing
    response = client.get("/page")

    assert response.status_code == 200

    csrf_token = response.headers["X-TEST-CSRF-TOKEN"]

    res = client.post("/page", data={
        "csrf_token": csrf_token
    })

    assert res.status_code == 200
