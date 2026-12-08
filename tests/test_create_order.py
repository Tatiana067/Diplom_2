import allure
import requests

from data import (
    EMPTY_INGREDIENTS,
    Flags,
    INVALID_INGREDIENTS,
    ResponseMessages,
    VALID_INGREDIENTS
)
from url import Url


@allure.suite('Создание заказа')
class TestCreateOrder:

    @allure.title('Успешное создание заказа с авторизацией и ингредиентами')
    def test_create_order_with_auth_and_ingredients_success(self, user):
        url = f'{Url.BASIC_URL}{Url.CREATE_ORDER}'
        headers = {'Authorization': user['token']}

        response = requests.post(url, json=VALID_INGREDIENTS, headers=headers)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body[Flags.SUCCESS] is True
        assert Flags.NUMBER in response_body[Flags.ORDER]

    @allure.title('Создание заказа без авторизации с валидными ингредиентами')
    def test_create_order_without_auth_success(self):
        url = f'{Url.BASIC_URL}{Url.CREATE_ORDER}'

        response = requests.post(url, json=VALID_INGREDIENTS)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body[Flags.SUCCESS] is True
        assert Flags.NUMBER in response_body[Flags.ORDER]

    @allure.title('Ошибка при создании заказа без ингредиентов')
    def test_create_order_without_ingredients_returns_400(self, user):
        url = f'{Url.BASIC_URL}{Url.CREATE_ORDER}'
        headers = {'Authorization': user['token']}

        response = requests.post(url, json=EMPTY_INGREDIENTS, headers=headers)
        response_body = response.json()

        assert response.status_code == 400
        assert response_body[Flags.SUCCESS] is False
        assert response_body[Flags.MESSAGE] == ResponseMessages.INGREDIENTS_REQUIRED

    @allure.title('Ошибка при создании заказа с неверным хешем ингредиентов')
    def test_create_order_invalid_ingredients_returns_500(self, user):
        url = f'{Url.BASIC_URL}{Url.CREATE_ORDER}'
        headers = {'Authorization': user['token']}

        response = requests.post(url, json=INVALID_INGREDIENTS, headers=headers)

        assert response.status_code == 500
