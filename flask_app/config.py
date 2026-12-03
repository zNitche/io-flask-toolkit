from io_flask_toolkit.io_extras import load_dotenv
import os


PROJECT_ROOT = os.path.abspath(os.path.dirname(__file__))
APP_ROOT = os.path.abspath(os.path.join(
    os.path.dirname(__file__), 'io_flask_app'))

load_dotenv(".env")


class Config:
    CURRENT_DIR = os.path.dirname(os.path.realpath(__file__))
    APP_DIR_PATH = os.path.join(CURRENT_DIR, "io_flask_app")
    MIGRATIONS_DIR_PATH = os.path.join(CURRENT_DIR, "database", "migrations")

    DEBUG_MODE = int(os.getenv("DEBUG", 0))

    LOGS_DIR_PATH = os.path.join(CURRENT_DIR, "logs")

    WHIMDB_SERVER_ADDRESS = os.getenv("WHIMDB_SERVER_ADDRESS")
    WHIMDB_SERVER_PORT = int(os.getenv("WHIMDB_SERVER_PORT", -1))

    # io db
    IO_SQLALCHEMY_DATABASE_URL = f"sqlite:////{CURRENT_DIR}/database/app.db"

    # io auth
    IO_AUTHENTICATION_LOGGED_IN_ROUTE = "core.root"
    IO_AUTHENTICATION_PASSWORD_CHECK_ROUTE = None
    IO_AUTHENTICATION_DEFAULT_AUTH_TOKEN_TTL = 500

    # io csrf
    IO_CSRF_TOKEN_SALT = "io_flask_toolkit_salt"
    IO_CSRF_TOKEN_TTL = 600
    IO_CSRF_TOKEN_FIELD_NAME = "io_csrf_token"
    IO_CSRF_TOKEN_HTTP_HEADER_NAME = "X-IO-CSRF-TOKEN"
    IO_CSRF_BARE_TOKEN_FIELD_NAME = "io_bare_csrf_token"
