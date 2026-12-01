# from flask import current_app
# from io_flask_app import db


# @current_app.teardown_appcontext
# def teardown_appcontext(exception=None):
#     db.close_session(exception=exception)


# @current_app.before_request
# def before_request():
#     io_flask_toolkit.before_request()

# TODO add caching to toolkit
# app.add_url_rule(rule="/static/<path:filename>", endpoint="static",
#                     view_func=blueprints.app_routes.static_content_handler)

# @current_app.route("/static/<path:filename>")
# def static_content_handler(filename: str):
#     forbdidden_characters = ["..", "~", "&", "//", "\\"]
#     parsed_filename = filename

#     for char in forbdidden_characters:
#         parsed_filename = parsed_filename.replace(char, "")

#     static_file_path = os.path.join(APP_ROOT, "static", parsed_filename)

#     if not os.path.exists(static_file_path):
#         return Response(status=404)

#     cache_time = int(request.args.get("cache_time", 3600))

#     return send_file(path_or_file=static_file_path, max_age=cache_time)
