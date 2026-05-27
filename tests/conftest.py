import pytest

from helpers.api_client import StellarBurgersClient
from helpers.data import unique_user


@pytest.fixture
def client() -> StellarBurgersClient:
    return StellarBurgersClient()


@pytest.fixture
def user_payload() -> dict:
    return unique_user()


@pytest.fixture
def registered_user(client, user_payload):
    response = client.register_user(user_payload)
    assert response.status_code == 200, response.text
    body = response.json()
    access_token = body["accessToken"]
    yield user_payload, access_token
    client.delete_user(access_token)


@pytest.fixture
def ingredient_ids(client) -> list[str]:
    response = client.get_ingredients()
    assert response.status_code == 200, response.text
    body = response.json()
    assert body.get("success") is True
    assert body.get("data"), "API did not return ingredients"
    return [item["_id"] for item in body["data"][:2]]