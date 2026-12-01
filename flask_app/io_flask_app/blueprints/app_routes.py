from flask import current_app
from io_flask_app import db


@current_app.teardown_appcontext
def teardown_appcontext(exception=None):
    db.close_session(exception=exception)


# @current_app.before_request
# def before_request():
#     io_flask_toolkit.before_request()
