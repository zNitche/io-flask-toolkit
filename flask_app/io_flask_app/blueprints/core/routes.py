from flask import Blueprint, Response, render_template
# from io_flask_toolkit.io_authentication.decorators import login_required
from io_flask_toolkit.io_i18n.decorators import io_localizable


core_blueprint = Blueprint("core", __name__, template_folder="templates",
                           static_folder="static", url_prefix="/")


@core_blueprint.route("/", methods=["GET"])
# @login_required
@io_localizable
def root(io_lang: str):
    return render_template("home.html")


@core_blueprint.route("/login", methods=["GET"])
def login():
    return Response(status=200)
