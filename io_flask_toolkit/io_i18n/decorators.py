from functools import wraps
from flask import request
from io_flask_toolkit.io_i18n import IoI18n


def io_localizable(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        i18n = IoI18n.get_from_current_app()
        io_lang: str | None = request.args.get(i18n.lang_query_key)

        return f(io_lang, *args, **kwargs)
    return decorated_function
