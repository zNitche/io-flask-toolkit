from functools import wraps
from flask import make_response

def override_cors():
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            res = f(*args, **kwargs)
            response = make_response(res)

            return response
        return wrapper

    return decorator
