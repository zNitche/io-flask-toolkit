from collections.abc import Iterable
from dataclasses import dataclass
import re
from flask import Flask, Response, request, make_response, Request


@dataclass
class CorsRouteRules:
    allowed_origins: list[str]
    allowed_methods: list[str]
    allowed_headers: list[str]
    exposed_headers: list[str] | None
    allow_credentials: bool
    max_age: int | None
    include_vary_header: bool


class IoCORS:
    def __init__(self, ruleset: dict[str, CorsRouteRules] | None = None):
        self.__ruleset = ruleset if ruleset else self.__get_default_ruleset()

    def __get_default_ruleset(self) -> dict[str, CorsRouteRules]:
        return {
            r".*": CorsRouteRules(allowed_origins=["*"],
                                  allowed_methods=["GET", "HEAD", "POST", "OPTIONS", "PUT",
                                                   "PATCH", "DELETE"],
                                  allowed_headers=["*"],
                                  exposed_headers=None,
                                  allow_credentials=False,
                                  max_age=None,
                                  include_vary_header=True)
        }

    def __get_rules_for_route(self, route: str) -> CorsRouteRules | None:
        for rule_key in self.__ruleset.keys():
            if bool(re.match(rule_key, route)):
                return self.__ruleset[rule_key]

        return None

    def setup(self, app: Flask):
        app.before_request(self.before_request_handler)
        app.after_request(self.after_request_handler)

    def before_request_handler(self):
        res = self.__pre_request()

        if res is not None:
            return res

    def after_request_handler(self, response: Response):
        response = self.__post_request(response)

        return response

    def __create_list(self, seq: Iterable) -> str:
        return ", ".join(seq)

    def __is_preflight(self, request: Request) -> bool:
        origin = request.headers.get("Origin")

        return (
            request.method == "OPTIONS" 
            and origin is not None 
            and "Access-Control-Request-Method" in request.headers
        )

    def __pre_request(self):
        ruleset = self.__get_rules_for_route(request.path)

        if ruleset is None:
            return
        
        origin = request.headers.get("Origin")
        resp_origin = "*" if "*" in ruleset.allowed_origins else origin
        is_origin_allowed = origin and origin in ruleset.allowed_origins
        
        if self.__is_preflight(request):
            if not "*" in ruleset.allowed_origins:
                if not is_origin_allowed:
                    return Response(status=403, response="Origin not allowed")

            response = make_response("", 204)
            response.headers["Access-Control-Allow-Origin"] = resp_origin
            response.headers["Access-Control-Allow-Methods"] = self.__create_list(
                ruleset.allowed_methods)
            response.headers["Access-Control-Allow-Headers"] = self.__create_list(
                ruleset.allowed_headers)

            if ruleset.max_age is not None:
                response.headers["Access-Control-Max-Age"] = ruleset.max_age

            return response
        
        # should add exceptions for 'safe' methods like GET
        if origin is not None and not is_origin_allowed:
            return Response(status=403, response="Origin not allowed")

    def __post_request(self, response: Response) -> Response:
        ruleset = self.__get_rules_for_route(request.path)

        if ruleset is None:
            return response

        origin = request.headers.get("Origin")

        if origin in ruleset.allowed_origins:
            response.headers["Access-Control-Allow-Origin"] = origin
            response.headers["Access-Control-Allow-Credentials"] = ruleset.allow_credentials

            if ruleset.exposed_headers:
                response.headers["Access-Control-Expose-Headers"] = self.__create_list(
                    ruleset.exposed_headers)

        if ruleset.include_vary_header:
            response.headers.add("Vary", "Origin")

        return response
