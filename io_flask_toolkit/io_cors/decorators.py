from functools import wraps
from .core import CorsRouteRules, CORS_OVERRIDE_ATTR_NAME

def override_cors(ruleset: CorsRouteRules):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            return f(*args, **kwargs)
        
        setattr(wrapper, CORS_OVERRIDE_ATTR_NAME, ruleset)

        return wrapper

    return decorator
