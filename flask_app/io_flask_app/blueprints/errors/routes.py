from flask import Blueprint, redirect, url_for


errors_blueprint = Blueprint("errors", __name__, template_folder="templates", static_folder="static")

@errors_blueprint.app_errorhandler(401)
def error_401(error):
    return redirect(url_for("core.login"))
