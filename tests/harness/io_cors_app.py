from flask import Flask, jsonify
from io_flask_toolkit.io_cors import override_cors, IoCORS, CorsRouteRules


def create_app(cors_ruleset: dict[str, CorsRouteRules] | None = None) -> Flask:
    app = Flask(__name__)
    app.config["TESTING"] = True

    IoCORS(ruleset=cors_ruleset).setup(app=app)

    @app.route("/api/data", methods=["GET", "PUT"])
    def api_data():
        return jsonify(ok=True)

    @app.route("/main", methods=["GET"])
    def main():
        return jsonify(ok=True)

    @app.route("/api/override", methods=["GET"])
    @override_cors(CorsRouteRules(allowed_origins=["*"]))
    def api_override():
        return jsonify(ok=True)

    return app
