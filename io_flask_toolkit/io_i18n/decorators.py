from functools import wraps
from flask import request
from io_flask_toolkit.io_i18n import IoI18n

def io_localizable(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        i18n = IoI18n.get_from_current_app()
        endpoint_name = str(request.endpoint)

        if endpoint_name not in i18n.localizable_endpoints:
           i18n.add_endpoint_to_localizables(endpoint_name)
           return i18n.redirect_to_localized_route()

        return f(*args, **kwargs)
    return decorated_function
