import allure
import requests

from data import (
    Flags,
    INVALID_LOGIN_DATA,
    ResponseMessages
)
from url import Url


@allure.suite('Логин пользователя')
class TestLoginUser:

    @allure.title('Успешный вход под существующим пользователем')
    def test_login_existing_user_success(self, user):
        url = f'{Url.BASIC_URL}{Url.LOGIN_USER}'
        payload = {
            'email': user['email'],
            'password': user['password']
        }

        response = requests.post(url, json=payload)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body[Flags.SUCCESS] is True
        assert response_body[Flags.USER]['email'] == user['email']
        assert response_body[Flags.USER]['name'] == user['name']
        assert Flags.ACCESS_TOKEN in response_body

    @allure.title('Ошибка при входе с неверным логином и паролем')
    def test_login_invalid_credentials_returns_401(self):
        url = f'{Url.BASIC_URL}{Url.LOGIN_USER}'

        response = requests.post(url, json=INVALID_LOGIN_DATA)
        response_body = response.json()

        assert response.status_code == 401
        assert response_body[Flags.SUCCESS] is False
        assert response_body[Flags.MESSAGE] == ResponseMessages.INCORRECT_LOGIN_DATA
