import pytest
import requests

from helpers import (
    delete_user,
    generate_user_data,
    register_new_user
)
from url import Url


@pytest.fixture
def user():
    """Создаёт нового уникального пользователя перед тестом и удаляет его после"""
    user_data = register_new_user()
    yield user_data
    delete_user(user_data['token'])


@pytest.fixture
def create_and_delete_user():
    """Генерирует данные для регистрации пользователя и удаляет его после теста"""
    user_data = {}

    def _create_payload():
        user_data.update(generate_user_data())
        return user_data

    yield _create_payload

    login_url = f'{Url.BASIC_URL}{Url.LOGIN_USER}'
    login_payload = {
        'email': user_data['email'],
        'password': user_data['password']
    }
    login_response = requests.post(login_url, json=login_payload)
    token = login_response.json().get('accessToken')
    delete_user(token)
