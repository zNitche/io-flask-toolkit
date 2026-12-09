from dataclasses import dataclass
from collections.abc import Iterable
from flask import Request


@dataclass
class CorsRouteRules:
    allowed_origins: list[str]
    allowed_methods: list[str]
    allowed_headers: list[str]
    exposed_headers: list[str] | None
    allow_credentials: bool
    max_age: int | None
    include_vary_header: bool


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
