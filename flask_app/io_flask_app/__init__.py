from flask import Flask
from config import Config
from io_flask_toolkit import IoFlaskToolkit
from io_flask_toolkit.io_logging import IoAppLogging
from io_flask_toolkit.io_db import IoDatabase
from io_flask_toolkit.io_extras.optional.in_memory_db import IoInMemoryDatabase
from io_flask_toolkit.io_csrf import IoCSRF
from io_flask_toolkit.io_static import IoStatic
from io_flask_toolkit.io_cors import IoCORS


db = IoDatabase()
auth_in_memo_db = IoInMemoryDatabase(db_id=1)

io_flask_toolkit = IoFlaskToolkit()


def __register_blueprints(app: Flask):
    from io_flask_app import blueprints

    app.register_blueprint(blueprints.errors_blueprint)
    app.register_blueprint(blueprints.core_blueprint)
    app.register_blueprint(blueprints.api_blueprint)


def __setup_in_memory_databases(app: Flask):
    is_debug = app.config.get("DEBUG_MODE", False)

    in_memory_db_address = app.config["WHIMDB_SERVER_ADDRESS"]
    in_memory_db_port = app.config["WHIMDB_SERVER_PORT"]

    auth_in_memo_db.setup(server_address=in_memory_db_address,
                          server_port=in_memory_db_port,
                          flush=False if is_debug else True)


def __setup_app_logging(app: Flask):
    app_logging = IoAppLogging(
        app=app,
        logs_filename="app.log",
        logs_path=app.config.get("LOGS_DIR_PATH"),
        backup_log_files_count=3)

    app_logging.setup()


def __setup_db(app: Flask):
    db.setup(app.config["IO_SQLALCHEMY_DATABASE_URL"])
    db.create_all()

    app.teardown_appcontext(db.close_session)


def __setup_io_flask_toolkit(app: Flask, db_models):
    io_flask_toolkit.init_io_authentication(
        app=app, in_memory_db=auth_in_memo_db, user_model=db_models.User)
    io_flask_toolkit.init_io_i18n(app=app, translations_path="./lang")

    io_flask_toolkit.init_app(app=app)


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=False,
                static_folder=None)

    app.secret_key = "debug_secret"
    app.config.from_object(config_class)

    from io_flask_app import models

    __setup_app_logging(app)
    __setup_in_memory_databases(app)
    __setup_db(app)

    # has to be registered before any other before_request handlers
    IoCORS().setup(app)

    IoCSRF.setup(app)
    IoStatic.setup(app)

    with app.app_context():
        __setup_io_flask_toolkit(app, models)
        __register_blueprints(app)

        app.logger.info(msg="app has been created")

        return app
