from flask import Response, request, send_file, Flask, url_for, current_app
from urllib.parse import quote, unquote
import os
import pathlib


def __is_inside_dir(parent_path: str, child_path: str) -> bool:
    parent = pathlib.Path(parent_path).resolve()
    child = pathlib.Path(child_path).resolve()

    return child.is_relative_to(parent)


def __sanitize_path(path: str) -> str:
    forbdidden_characters = ["..", "~", "&", "//", "\\"]
    parsed_path = path

    for char in forbdidden_characters:
        parsed_path = parsed_path.replace(char, "")

    return parsed_path


def setup_app(app: Flask):
    app.context_processor(
        lambda: {"get_static_resource": get_static_resource_context_processor})
    app.add_url_rule(rule="/static/<path:filename>", endpoint="static",
                     view_func=static_content_handler)


def get_static_resource_context_processor(path: str,
                                          cache_time: int | None = 3600):
    e_path = quote(path, safe="/")
    return url_for('static', filename=e_path, cache_time=cache_time)


def static_content_handler(filename: str):
    filename = unquote(filename)
    parsed_filename = __sanitize_path(filename)

    static_dir_path = os.path.join(current_app.root_path, "static")
    static_file_path = os.path.join(static_dir_path, parsed_filename)

    if not os.path.exists(static_file_path):
        return Response(status=404)

    if not __is_inside_dir(static_dir_path, static_file_path):
        current_app.logger.warning(
            f"tried to access tatic file outside static dir: {static_file_path}")
        return Response(status=403)

    cache_time = int(request.args.get("cache_time", 3600))

    return send_file(path_or_file=static_file_path, max_age=cache_time)
