from collections.abc import Iterable
from flask import Flask, Response, request, make_response


class IoCORS:
    def __init__(self, allowed_origins: set[str] | None = None,
                 allowed_methods: set[str] | None = None,
                 allowed_headers: set[str] | None = None,
                 exposed_headers: set[str] | None = None,
                 allow_credentials: bool = False,
                 max_age: int | None = None,
                 include_vary_header: bool = True):
    
        self.__allowed_origins = {
            "*"} if allowed_origins is None else allowed_origins
        self.__allowed_methods = {"GET", "HEAD", "POST", "OPTIONS", "PUT",
                                  "PATCH", "DELETE"} if allowed_methods is None else allowed_methods
        self.__allowed_headers = {
            "*"} if allowed_headers is None else allowed_headers

        self.__exposed_headers = exposed_headers
    
        self.__allow_credentials = allow_credentials
        self.__max_age = max_age
        self.__include_vary_header = include_vary_header

    def setup(self, app: Flask):
        app.before_request(self.before_request_handler)
        app.after_request(self.after_request_handler)

    def before_request_handler(self):
        res = self.__preflight_check()

        if res is not None:
            return res

    def after_request_handler(self, response: Response):
        response = self.__post_request(response)

        return response

    def __create_list(self, seq: Iterable) -> str:
        return ", ".join(seq)

    def __preflight_check(self):
        origin = request.headers.get("Origin")

        if "*" not in self.__allowed_origins:
            if origin and origin not in self.__allowed_origins:
                return Response(status=403, response="Origin not allowed")

        if request.method != "OPTIONS":
            return

        response = make_response("", 204)
        response.headers["Access-Control-Allow-Methods"] = self.__create_list(
            self.__allowed_methods)
        response.headers["Access-Control-Allow-Headers"] = self.__create_list(
            self.__allowed_headers)
        
        if self.__include_vary_header is not None:
            response.headers["Access-Control-Max-Age"] = self.__include_vary_header

        return response

    def __post_request(self, response: Response) -> Response:
        origin = request.headers.get("Origin")

        if origin in self.__allowed_origins:
            response.headers["Access-Control-Allow-Origin"] = origin
            response.headers["Access-Control-Allow-Credentials"] = self.__allow_credentials

            if self.__exposed_headers:
                response.headers["Access-Control-Expose-Headers"] = self.__create_list(
                    self.__exposed_headers)

        if self.__include_vary_header:
            response.headers.add("Vary", "Origin")

        return response
