from functools import wraps
from flask import current_app
from io_flask_toolkit.io_i18n import IoI18n


def io_localizable(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        i18n = IoI18n.get_from_current_app()

        endpoint_name: str | None = None

        for url_rule in current_app.url_map.iter_rules():
            endpoint = url_rule.endpoint

            if current_app.view_functions.get(endpoint) == decorated_function:
                endpoint_name = endpoint
                break

        if endpoint_name:
            i18n.add_endpoint_to_localizables(endpoint_name)

        return f(*args, **kwargs)
    return decorated_function
