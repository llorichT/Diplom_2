import requests

from helpers import urls


class StellarBurgersClient:
    TIMEOUT = 15

    def register_user(self, payload: dict) -> requests.Response:
        return requests.post(urls.REGISTER_USER, json=payload, timeout=self.TIMEOUT)

    def login_user(self, payload: dict) -> requests.Response:
        return requests.post(urls.LOGIN_USER, json=payload, timeout=self.TIMEOUT)

    def delete_user(self, access_token: str) -> requests.Response:
        return requests.delete(urls.DELETE_USER, headers={"Authorization": access_token}, timeout=self.TIMEOUT)

    def get_ingredients(self) -> requests.Response:
        return requests.get(urls.INGREDIENTS, timeout=self.TIMEOUT)

    def create_order(self, ingredients: list[str] | None = None, access_token: str | None = None) -> requests.Response:
        headers = {}
        if access_token:
            headers["Authorization"] = access_token
        payload = {"ingredients": ingredients} if ingredients is not None else {"ingredients": []}
        return requests.post(urls.ORDERS, json=payload, headers=headers, timeout=self.TIMEOUT)