try:
    from io_flask_toolkit.io_db.io_model_base import IoModelBase
    from io_flask_toolkit.io_db.io_database import IoDatabase
    from io_flask_toolkit.io_db.pagination import IoPagination
except ImportError as e:
    raise Exception(
        "io_db can't be imported, make sure toolkit "
        "has been installed with 'sql' support") from e
