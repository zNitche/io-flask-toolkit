import pytest
from sqlalchemy import Integer, String
from sqlalchemy.orm import mapped_column, Mapped
from io_flask_toolkit.io_db import IoModelBase, IoDatabase


class Item(IoModelBase):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(
        String(20), unique=False, nullable=False)


@pytest.fixture(scope="module")
def db_client():
    db = IoDatabase()

    db.setup(db_url="sqlite:///:memory:")
    db.create_all()

    return db
