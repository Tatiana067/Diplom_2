class ResponseMessages:
    """Ожидаемые сообщения в ответах API"""
    INGREDIENTS_REQUIRED = 'Ingredient ids must be provided'
    USER_ALREADY_EXISTS = 'User already exists'
    REQUIRED_FIELDS_MISSING = 'Email, password and name are required fields'
    INCORRECT_LOGIN_DATA = 'email or password are incorrect'


class Flags:
    """Ключи (поля) для проверки тел ответов API"""
    SUCCESS = 'success'
    MESSAGE = 'message'
    ACCESS_TOKEN = 'accessToken'
    USER = 'user'
    ORDER = 'order'
    NUMBER = 'number'


# --- Тестовые данные ---

EXISTING_USER = {
    'email': 'Yuri_Gagarin67@yandex.ru',
    'password': '12041961',
    'name': 'Юрий'
}

USER_WITHOUT_EMAIL = {
    'password': '12041961',
    'name': 'Юрий'
}

USER_WITHOUT_PASSWORD = {
    'email': 'Yuri_Gagarin67@yandex.ru',
    'name': 'Юрий'
}

USER_WITHOUT_NAME = {
    'email': 'Yuri_Gagarin67@yandex.ru',
    'password': '12041961'
}

INVALID_LOGIN_DATA = {
    'email': 'non_existent_user_12345@yandex.ru',
    'password': 'wrong_password_12345'
}

VALID_INGREDIENTS = {
    'ingredients': [
        '60d3b41abdacab0026a733c6',
        '609646e4dc916e00276b2870'
    ]
}

INVALID_INGREDIENTS = {
    'ingredients': [
        'invalid_hash_12345'
    ]
}

EMPTY_INGREDIENTS = {
    'ingredients': []
}

