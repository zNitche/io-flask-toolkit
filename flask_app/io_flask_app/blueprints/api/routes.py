from flask import Blueprint, jsonify
from io_flask_toolkit.io_cors import CorsRouteRules, override_cors


api_blueprint = Blueprint("api", __name__, template_folder="templates",
                          static_folder="static", url_prefix="/api")


@api_blueprint.route("/health-check", methods=["GET", "POST"])
@override_cors(CorsRouteRules(allowed_origins=[]))
def health_check():
    return jsonify({"status": "ok"}), 200
