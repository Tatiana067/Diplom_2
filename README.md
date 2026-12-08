# Diplom_2
# Дипломный проект. Задание 2: Тестирование API

Автотесты для проверки API сервиса **Stellar Burgers** с формированием отчётов **Allure**.

## Структура проекта
* `tests/` — директория с тестами:
  * `test_create_user.py` — тесты создания пользователя (`TestCreateUser`).
  * `test_login_user.py` — тесты авторизации пользователя (`TestLoginUser`).
  * `test_create_order.py` — тесты создания заказа (`TestCreateOrder`).
* `conftest.py` — фикстуры для подготовки и очистки тестовых данных (создание пользователя, получение токена, удаление после теста).
* `data.py` — тестовые данные, флаги и ожидаемые тексты ответов (`Flags`, `ResponseMessages`, наборы ингредиентов и пользователей).
* `helpers.py` — вспомогательные функции для генерации тестовых данных.
* `url.py` — базовый URL и эндпоинты API (`Url`).
* `pytest.ini` — конфигурационный файл `pytest`.
* `requirements.txt` — список зависимостей проекта (`pytest`, `requests`, `allure-pytest` и др.).

## Запуск тестов

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Запустите тесты с сохранением результатов для Allure:
```bash
pytest --alluredir=allure-results
```

3. Сформируйте и откройте отчёт Allure в браузере:
```bash
allure serve allure-results
```

## Что проверяют тесты

### 1. Создание пользователя (`test_create_user.py`)
1. **`test_create_unique_user_success`** — проверяет создание уникального пользователя (статус `200`, `success: True`, совпадение `email` и `name`, наличие `accessToken`).
2. **`test_create_existing_user_returns_403`** — проверяет ошибку при регистрации уже существующего пользователя (статус `403`, `success: False`, сообщение о том, что пользователь уже существует).
3. **`test_create_user_missing_field_returns_403`** *(3 варианта)* — параметризованный тест, проверяющий ошибку при отсутствии одного из обязательных полей (`email`, `password` или `name` — статус `403`, `success: False`, сообщение об обязательных полях).

### 2. Логин пользователя (`test_login_user.py`)
4. **`test_login_existing_user_success`** — проверяет авторизацию под существующим пользователем (статус `200`, `success: True`, совпадение `email` и `name`, наличие `accessToken`).
5. **`test_login_invalid_credentials_returns_401`** — проверяет ошибку при входе с неверным логином и паролем (статус `401`, `success: False`, сообщение о некорректных данных).

### 3. Создание заказа (`test_create_order.py`)
6. **`test_create_order_with_auth_and_ingredients_success`** — проверяет создание заказа авторизованным пользователем с валидными ингредиентами (статус `200`, `success: True`, наличие номера заказа).
7. **`test_create_order_without_auth_success`** — проверяет создание заказа без авторизации с валидными ингредиентами (статус `200`, `success: True`, наличие номера заказа).
8. **`test_create_order_without_ingredients_returns_400`** — проверяет ошибку при передаче пустого списка ингредиентов (статус `400`, `success: False`, сообщение о необходимости передать ингредиенты).
9. **`test_create_order_invalid_ingredients_returns_500`** — проверяет ответ сервера при передаче невалидного хеша ингредиентов (статус `500`).

