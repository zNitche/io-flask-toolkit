from functools import wraps
from flask import request


def io_localizable(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        io_lang: str | None = request.args.get("lang", None)

        return f(io_lang, *args, **kwargs)
    return decorated_function
