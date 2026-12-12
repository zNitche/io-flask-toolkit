from flask import Flask, jsonify
from io_flask_toolkit.io_csrf import IoCSRF, decorators


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = "secret_key"

    app.config["TESTING"] = True
    app.config["IO_CSRF_TOKEN_FIELD_NAME"] = "csrf_token"

    IoCSRF().setup(app=app)

    @app.route("/page", methods=["GET", "POST"])
    @decorators.csrf_protected()
    def submit_route():
        return jsonify(ok=True)
    
    # workaround for session clusterf*ck during testing
    @app.after_request
    def after_request(response):
        response.headers.set("X-TEST-CSRF-TOKEN", IoCSRF.generate_token())
        return response

    return app
