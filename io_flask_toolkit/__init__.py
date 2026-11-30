# most modules origin https://github.com/zNitche/IOr

__version__ = "0.0.0"

FLASK_EXTENSION_NAME = "io_flask_toolkit"

from typing import TYPE_CHECKING
from flask import Flask
from io_flask_toolkit.io_authentication import IoAuthenticationManager, IoBaseUserModel

# for pylance
if TYPE_CHECKING:
    from io_flask_toolkit.io_extras import IoInMemoryDatabase


class IoFlaskToolkit:
    def __init__(self) -> None:
        self.__authentication_manager: IoAuthenticationManager | None = None

    @property
    def authentication_manager(self):
        return self.__authentication_manager

    def init_io_authentication(self, app: Flask, in_memory_db: IoInMemoryDatabase, user_model: type[IoBaseUserModel]):
        logged_in_route = app.config.get("IO_AUTHENTICATION_LOGGED_IN_ROUTE")
        password_authentication_route = app.config.get("IO_AUTHENTICATION_PASSWORD_CHECK_ROUTE")
        default_auth_token_ttl = app.config.get("IO_AUTHENTICATION_DEFAULT_AUTH_TOKEN_TTL", 600)

        if not logged_in_route:
            raise Exception("IO_AUTHENTICATION_LOGGED_IN_ROUTE is not set or set to None")

        self.__authentication_manager = IoAuthenticationManager(auth_db=in_memory_db,
                                                                user_model=user_model,
                                                                logged_in_route=logged_in_route,
                                                                password_authentication_route=password_authentication_route,
                                                                default_auth_token_ttl=default_auth_token_ttl)

    def init_app(self, app: Flask):
        app.extensions[FLASK_EXTENSION_NAME] = self
