import allure
import pytest


@allure.epic("Stellar Burgers API")
@allure.feature("Создание пользователя")
@pytest.mark.users
class TestUserCreation:
    @allure.title("Создать уникального пользователя")
    def test_create_unique_user_success(self, client, user_payload):
        response = client.register_user(user_payload)
        body = response.json()
        try:
            assert response.status_code == 200
            assert body["success"] is True
            assert body["user"]["email"] == user_payload["email"]
            assert body["user"]["name"] == user_payload["name"]
            assert body["accessToken"].startswith("Bearer ")
            assert body["refreshToken"]
        finally:
            if body.get("accessToken"):
                client.delete_user(body["accessToken"])

    @allure.title("Нельзя создать пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_error(self, client, registered_user):
        user_payload, _ = registered_user
        response = client.register_user(user_payload)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == "User already exists"

    @allure.title("Нельзя создать пользователя без обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field_returns_error(self, client, user_payload, missing_field):
        user_payload.pop(missing_field)
        response = client.register_user(user_payload)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == "Email, password and name are required fields"