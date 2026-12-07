from flask import Flask, Response, request, abort, make_response


class IoCORS:
    def __init__(self, origins: set[str], methods: set[str], headers: set[str]):
        self.__origins = origins
        self.__methods = methods
        self.__headers = headers

    def setup(self, app: Flask):
        app.before_request(self.before_request_handler)
        app.after_request(self.after_request_handler)

    def before_request_handler(self):
        self.__preflight_check()

    def after_request_handler(self, response: Response):
        response = self.__post_request(response)

        return response

    def __preflight_check(self):
        origin = request.headers.get("Origin")

        if origin and origin not in self.__origins:
            abort(404)

        if request.method != "OPTIONS":
            return

        response = make_response("", 204)
        response.headers["Access-Control-Allow-Methods"] = ", ".join(
            self.__methods)
        response.headers["Access-Control-Allow-Headers"] = ", ".join(
            self.__headers)
        response.headers["Access-Control-Max-Age"] = 600

    def __post_request(self, response: Response) -> Response:
        origin = request.headers.get("Origin")

        if origin in self.__origins:        
            response.headers["Access-Control-Allow-Origin"] = origin
            response.headers["Access-Control-Allow-Credentials"] = "true"
            response.headers["Access-Control-Expose-Headers"] = ""

        response.headers.add("Vary", "Origin")
        return response

