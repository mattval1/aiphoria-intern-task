import pytest
from app.storage.memory_store import MemoryStore

def test_merge():
    store = MemoryStore()

    print("Testing deep merge..")

    result1 = store.update_public_data("test_convo", {
        "foo": "bar",
        "k2": {"sk3": 15, "sk4": None},
        "k3": [1, 2, 3, "foo"]
    })

    result2 = store.update_public_data("test_convo", {
        "k2": {"sk4": "val4", "sk5": 42},
        "k3": None,
        "k10": "val10"
    })

    expected = {
        "foo": "bar",
        "k2": {"sk3": 15, "sk4": "val4", "sk5": 42},
        "k3": None,
        "k10": "val10"
    }

    data = store.get_public_data("test_convo")

    assert data == expected

def test_missing_convo():
    store = MemoryStore()
    result = store.get_public_data("test_convo")
    assert result is None

def test_public_and_private():
    store = MemoryStore()

    public = store.update_public_data("test_convo", {
        "foo": "bar"
    })

    private = store.update_private_data("test_convo", {
        "phone": "11198882"
    })

    expected_public = {
        "foo": "bar"
    }
    expected_private = {
        "phone": "11198882"
    }

    get_public = store.get_public_data("test_convo")
    get_private = store.get_private_data("test_convo")

    assert get_public == expected_public
    assert get_private == expected_private