# most modules origin https://github.com/zNitche/IOr

from io_flask_toolkit.io_i18n import IoI18n
from io_flask_toolkit.io_authentication import IoAuthenticationManager, IoBaseUserModel
from flask import Flask, current_app
from typing import TYPE_CHECKING

FLASK_EXTENSION_NAME = "io_flask_toolkit"


# for pylance
if TYPE_CHECKING:
    from io_flask_toolkit.io_extras import IoInMemoryDatabase


class IoFlaskToolkit:
    def __init__(self) -> None:
        self.__authentication_manager: IoAuthenticationManager | None = None
        self.__i18n: IoI18n | None = None

    @property
    def modules(self):
        return [self.__authentication_manager, self.__i18n]

    @staticmethod
    def get_from_current_app() -> IoFlaskToolkit:
        extension = current_app.extensions.get(FLASK_EXTENSION_NAME)

        if not extension:
            raise Exception("IoFlaskToolkit has not been initialized")

        return extension
    
    @staticmethod
    def get_module_from_current_app[T](mod: type[T]) -> T:
        extension = IoFlaskToolkit.get_from_current_app()

        for module in extension.modules:
            if isinstance(module, mod):
                return module
            
        raise Exception(f"no available module for {mod.__name__}")

    @property
    def i18n(self):
        return self.__i18n

    @property
    def authentication_manager(self):
        return self.__authentication_manager

    def init_io_authentication(self, app: Flask, in_memory_db: IoInMemoryDatabase,
                               user_model: type[IoBaseUserModel]):
        logged_in_route = app.config.get("IO_AUTHENTICATION_LOGGED_IN_ROUTE")
        password_authentication_route = app.config.get(
            "IO_AUTHENTICATION_PASSWORD_CHECK_ROUTE")
        default_auth_token_ttl = app.config.get(
            "IO_AUTHENTICATION_DEFAULT_AUTH_TOKEN_TTL", 600)

        if not logged_in_route:
            raise Exception(
                "IO_AUTHENTICATION_LOGGED_IN_ROUTE is not set or set to None")

        self.__authentication_manager = IoAuthenticationManager(auth_db=in_memory_db,
                                                                user_model=user_model,
                                                                logged_in_route=logged_in_route,
                                                                password_authentication_route=password_authentication_route,
                                                                default_auth_token_ttl=default_auth_token_ttl)

        app.context_processor(lambda: {
                              "io_current_user": lambda: self.__authentication_manager.current_user})  # type: ignore

    def init_io_i18n(self, app: Flask, translations_path: str,
                     lang_query_key: str = "lang", default_lang: str = "en"):
        self.__i18n = IoI18n(translations_path=translations_path,
                             lang_query_key=lang_query_key, default_lang=default_lang)
        self.__i18n.setup(app)

    def __before_request(self):
        if self.__i18n:
            res = self.__i18n.before_request()
            if res is not None:
                return res

    def __teardown_appcontext(self, exception=None):
        pass

    def init_app(self, app: Flask):
        app.before_request(self.__before_request)
        app.teardown_appcontext(self.__teardown_appcontext)

        app.extensions[FLASK_EXTENSION_NAME] = self
