from flask import Blueprint, Response, jsonify


api_blueprint = Blueprint("api", __name__, template_folder="templates",
                           static_folder="static", url_prefix="/api")


@api_blueprint.route("/health-check", methods=["GET", "POST"])
def health_check():
    return jsonify({"status": "ok"}), 200