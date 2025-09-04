import pytest
from fastapi.testclient import TestClient
from pygments.lexers import data

from app.main import app

client = TestClient(app)

def test_healthcheck():
    response = client.get("/healthcheck")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "message": "Hello World"}

def test_public_endpoints():
    convo_id = "test_convo"

    data = {"data": {
        "name": "John doe",
        "loan_amount": 100,
        "status": "approved"
    }}

    response = client.post(f"/v1/conversations/{convo_id}/public-data", json=data)
    assert response.status_code == 200

    result = response.json()
    assert result["convo_id"] == convo_id
    assert result["data"] == data["data"]

    response = client.get(f"/v1/conversations/{convo_id}/public-data")
    assert response.status_code == 200
    assert response.json() == result

def test_api_merge():
    convo_id = "test_convo1"

    data1 = {"data": {
        "foo": "bar",
        "k2": {"sk3": 15, "sk4": None},
        "k3": [1, 2, 3, "foo"]
    }}

    response = client.post(f"/v1/conversations/{convo_id}/public-data", json=data1)
    assert response.status_code == 200

    data2 = {"data": {
        "k2": {"sk4": "val4", "sk5": 42},
        "k3": None,
        "k10": "val10"
    }}

    response = client.post(f"/v1/conversations/{convo_id}/public-data", json=data2)
    assert response.status_code == 200

    expected = {
        "convo_id": convo_id,
        "data": {
            "foo": "bar",
            "k2": {"sk3": 15, "sk4": "val4", "sk5": 42},
            "k3": None,
            "k10": "val10"
        }}

    assert response.json() == expected

def test_nonexistent_get():
    convo_id = "nonexistent"

    response = client.get(f"/v1/conversations/{convo_id}/public-data")
    assert response.status_code == 404

def test_delete():
    convo_id = "test_convo2"

    data = {"data": {
        "foo": "bar",
        }
    }
    client.post(f"/v1/conversations/{convo_id}/public-data", json=data)
    response = client.delete(f"/v1/conversations/{convo_id}/public-data")
    assert response.status_code == 200

    response = client.get(f"/v1/conversations/{convo_id}/public-data")
    assert response.json()["data"] == {}

def test_private_and_public():
    convo_id = "test_convo3"

    public_data = {"data": {
        "foo": "bar"
    }}

    private_data = {"data": {
        "phone": "14241241"
    }}

    client.post(f"/v1/conversations/{convo_id}/public-data", json=public_data)
    client.post(f"/v1/conversations/{convo_id}/private-data", json=private_data)

    public_response = client.get(f"/v1/conversations/{convo_id}/public-data")
    private_response = client.get(f"/v1/conversations/{convo_id}/private-data")

    assert public_response.json()["data"] == public_data["data"]
    assert private_response.json()["data"] == private_data["data"]
    assert public_response.json()["data"] != private_response.json()["data"]

def test_header():
    headers = {"aplm-correlation-id": "test-correlation"}
    response = client.get("/v1/conversations/test/public-data", headers=headers)

    assert response.status_code == 404