from functools import wraps
from flask import request
from io_flask_toolkit.io_i18n import IoI18n


# I wanted it to be run once at endpoint registration, but it is paint to get it right and simple
# and performance overhaul doing it this way is minimal anyway
def io_localizable(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        i18n = IoI18n.get_from_current_app()
        endpoint_name = str(request.endpoint)

        if endpoint_name not in i18n.localizable_endpoints:
            i18n.add_endpoint_to_localizables(endpoint_name)

            # here before_request has already fired so so
            if i18n.should_add_localization_query_param():
                return i18n.redirect_to_localized_route()

        return f(*args, **kwargs)
    return decorated_function
