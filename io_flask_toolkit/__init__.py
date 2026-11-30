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

    def init_io_authentication(self, in_memory_db: IoInMemoryDatabase, user_model: type[IoBaseUserModel]):
        self.__authentication_manager = IoAuthenticationManager(auth_db=in_memory_db,
                                                                user_model=user_model,
                                                                logged_in_route="core.root",
                                                                password_authentication_route=None)

    def init_app(self, app: Flask):
        app.extensions[FLASK_EXTENSION_NAME] = self
