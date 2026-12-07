import random
import string
import requests
from url import Url


def generate_random_string(length=10):
    """Генерирует случайную строку из маленьких английских букв"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_user_data():
    """Создаёт словарь с уникальными данными для нового пользователя"""
    return {
        'email': f'{generate_random_string(10)}@yandex.ru',
        'password': generate_random_string(10),
        'name': generate_random_string(10)
    }


def register_new_user():
    """Регистрирует нового пользователя через API и возвращает его данные + токен"""
    user_data = generate_user_data()
    url = f'{Url.BASIC_URL}{Url.REGISTER_USER}'
    response = requests.post(url, json=user_data)

    if response.status_code == 200:
        user_data['token'] = response.json().get('accessToken')
        return user_data
    return None


def delete_user(token):
    """Удаляет пользователя по токену после прохождения теста"""
    url = f'{Url.BASIC_URL}{Url.USER_DATA}'
    headers = {'Authorization': token}
    requests.delete(url, headers=headers)
