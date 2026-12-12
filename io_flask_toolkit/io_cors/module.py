import re
from flask import Flask, Response, request, make_response, Request
from io_flask_toolkit.io_cors.core import CorsRouteRules, is_origin_allowed, \
    create_list, is_preflight, get_origin_for_response, get_ruleset_for_override


class IoCORS:
    def __init__(self, ruleset: dict[str, CorsRouteRules] | None = None):
        self.__ruleset = ruleset if ruleset is not None else self.__get_default_ruleset()

    def __get_default_ruleset(self) -> dict[str, CorsRouteRules]:
        return {
            r".*": CorsRouteRules()
        }

    def __get_rules_for_route(self, request: Request) -> CorsRouteRules | None:
        ruleset_override = get_ruleset_for_override(request)

        if ruleset_override:
            return ruleset_override

        for rule_key in self.__ruleset.keys():
            if bool(re.match(rule_key, request.path)):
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

    def __pre_request(self):
        ruleset = self.__get_rules_for_route(request)

        if ruleset is None:
            return

        origin = request.headers.get("Origin")
        origin_allowed = is_origin_allowed(
            origin, ruleset.allowed_origins)

        if not is_preflight(request):
            # maybe should add exceptions for 'safe' methods like GET
            if not origin_allowed:
                return Response(status=403, response="Origin not allowed")

            return

        response_target_origin = get_origin_for_response(
            origin, ruleset.allowed_origins)

        if not origin_allowed or response_target_origin is None:
            return Response(status=403, response="Origin not allowed")

        response = make_response("", 204)
        response.headers["Access-Control-Allow-Origin"] = response_target_origin
        response.headers["Access-Control-Allow-Methods"] = create_list(
            ruleset.allowed_methods)
        response.headers["Access-Control-Allow-Headers"] = create_list(
            ruleset.allowed_headers)

        if ruleset.max_age is not None:
            response.headers["Access-Control-Max-Age"] = ruleset.max_age

        return response

    def __post_request(self, response: Response) -> Response:
        ruleset = self.__get_rules_for_route(request)

        if ruleset is None:
            return response

        if ruleset.include_vary_header:
            response.headers.add("Vary", "Origin")

        origin = request.headers.get("Origin")
        origin_allowed = is_origin_allowed(
            origin, ruleset.allowed_origins)
        response_target_origin = get_origin_for_response(
            origin, ruleset.allowed_origins)

        if not origin_allowed or response_target_origin is None:
            return response

        response.headers["Access-Control-Allow-Origin"] = response_target_origin
        response.headers["Access-Control-Allow-Credentials"] = "true" if ruleset.allow_credentials else "false"

        if ruleset.exposed_headers:
            response.headers["Access-Control-Expose-Headers"] = create_list(
                ruleset.exposed_headers)

        return response
