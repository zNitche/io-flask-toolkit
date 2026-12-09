from dataclasses import dataclass, field
from collections.abc import Iterable
from flask import Request, current_app


CORS_OVERRIDE_ATTR_NAME = "IO_CORS_OVERRIDE"


@dataclass
class CorsRouteRules:
    allowed_origins: list[str] = field(default_factory=lambda: ["*"])
    allowed_methods: list[str] = field(default_factory=lambda: ["GET", "HEAD",
                                                                "POST", "OPTIONS", "PUT", "PATCH", "DELETE"])
    allowed_headers: list[str] = field(default_factory=list)
    exposed_headers: list[str] | None = None
    allow_credentials: bool = False
    max_age: int | None = None
    include_vary_header: bool = True


def create_list(seq: Iterable) -> str:
    return ", ".join(seq)


def is_preflight(request: Request) -> bool:
    origin = request.headers.get("Origin")

    return (
        request.method == "OPTIONS"
        and origin is not None
        and "Access-Control-Request-Method" in request.headers
    )


def is_origin_allowed(origin: str | None, allowed_origins: list[str]) -> bool:
    if "*" in allowed_origins:
        return True

    return origin is not None and origin in allowed_origins


def get_origin_for_response(origin: str | None, allowed_origins: list[str]) -> str | None:
    if not origin:
        return None

    if "*" in allowed_origins:
        return "*"

    if origin in allowed_origins:
        return origin

    return None


def get_ruleset_for_override(request: Request) -> CorsRouteRules | None:
    if not request.endpoint:
        return None

    vf = current_app.view_functions.get(request.endpoint)

    if not vf:
        return None

    return getattr(vf, CORS_OVERRIDE_ATTR_NAME, None)
