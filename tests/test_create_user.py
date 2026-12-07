import allure
import pytest
import requests

from data import (
    EXISTING_USER,
    Flags,
    ResponseMessages,
    USER_WITHOUT_EMAIL,
    USER_WITHOUT_NAME,
    USER_WITHOUT_PASSWORD
)
from url import Url


@allure.suite('Создание пользователя')
class TestCreateUser:

    @allure.title('Успешное создание уникального пользователя')
    def test_create_unique_user_success(self, create_and_delete_user):
        payload = create_and_delete_user()
        url = f'{Url.BASIC_URL}{Url.REGISTER_USER}'

        response = requests.post(url, json=payload)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body[Flags.SUCCESS] is True
        assert response_body[Flags.USER]['email'] == payload['email']
        assert response_body[Flags.USER]['name'] == payload['name']
        assert Flags.ACCESS_TOKEN in response_body

    @allure.title('Ошибка при создании пользователя, который уже зарегистрирован')
    def test_create_existing_user_returns_403(self):
        url = f'{Url.BASIC_URL}{Url.REGISTER_USER}'

        response = requests.post(url, json=EXISTING_USER)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body[Flags.SUCCESS] is False
        assert response_body[Flags.MESSAGE] == ResponseMessages.USER_ALREADY_EXISTS

    @allure.title('Ошибка при создании пользователя без одного из обязательных полей')
    @pytest.mark.parametrize('payload', [
        USER_WITHOUT_EMAIL,
        USER_WITHOUT_PASSWORD,
        USER_WITHOUT_NAME
    ])
    def test_create_user_missing_field_returns_403(self, payload):
        url = f'{Url.BASIC_URL}{Url.REGISTER_USER}'

        response = requests.post(url, json=payload)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body[Flags.SUCCESS] is False
        assert response_body[Flags.MESSAGE] == ResponseMessages.REQUIRED_FIELDS_MISSING
