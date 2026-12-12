from tests.harness.io_db_entrypoint import db_client, Item
from io_flask_toolkit.io_db import IoPagination

def test_item_insert(db_client):
    assert Item.query().first() == None

    item = Item(name="1")
    db_client.add(item)

    res = Item.query().first()
    
    assert res != None
    assert res.name == "1"


def test_remove_item(db_client):
    item = Item.query().first()
    db_client.remove(item)

    res = Item.query().first()
    
    assert res == None


def test_query_item(db_client):
    for id in range(20):
        item = Item(name=str(id))
        db_client.add(item)

    assert len(Item.query().all()) == 20
    assert Item.query().count() == 20
    
    first_item = Item.query().first()

    assert first_item != None
    assert first_item.name == "0"

    tenth_item = Item.query().filter_by(name="10").first()

    assert tenth_item != None
    assert tenth_item.name == "10"


def test_update_item(db_client):
    first_item = Item.query().first()

    assert first_item != None
    assert first_item.name == "0"

    first_item.name = "100"
    db_client.commit()

    first_item = Item.query().first()

    assert first_item != None
    assert first_item.name == "100"

    db_client.update_instance(first_item, {"name": "101"})
    first_item = Item.query().first()

    assert first_item != None
    assert first_item.name == "101"


def test_limiting(db_client):
    limited_q = Item.query().limit(10)
    offset_q = Item.query().offset(5)

    assert limited_q.count() == 10
    assert offset_q.count() == 15

    first_item_with_offset = offset_q.first()

    assert first_item_with_offset != None
    assert first_item_with_offset.name == "5"


def test_pagination(db_client):
    items_query = Item.query()

    pagination = IoPagination(query=items_query, items_per_page=10, page_id=0)

    assert pagination.items_per_page == 10
    assert pagination.total_items_count == 20
    assert len(pagination.items) == 10

    first_page_item = pagination.items[0]

    assert first_page_item.name == "101" # type: ignore

    assert pagination.has_next == True
    assert pagination.has_prev == False
    assert pagination.next_num == 1
    assert pagination.prev_num == 1
