from flask import Blueprint, Response, render_template
# from io_flask_toolkit.io_authentication.decorators import login_required


core_blueprint = Blueprint("core", __name__, template_folder="templates",
                 static_folder="static", url_prefix="/")


@core_blueprint.route("/", methods=["GET"])
# @login_required
def root():
    return render_template("home.html")


@core_blueprint.route("/login", methods=["GET"])
def login():
    return Response(status=200)
