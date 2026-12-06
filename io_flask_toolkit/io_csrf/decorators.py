from functools import wraps
from flask import abort, request
from io_flask_toolkit.io_csrf.module import IoCSRF


def csrf_protected(skipped_methods=["GET"]):
    def inner_wrapper(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if request.method not in skipped_methods:
                valid = IoCSRF.check_csrf_protected_request()

                if not valid:
                    abort(403)

            return f(*args, **kwargs)
        return decorated_function
    return inner_wrapper
