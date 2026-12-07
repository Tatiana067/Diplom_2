class ResponseMessages:
    """Ожидаемые сообщения в ответах API"""
    # Успешные ответы
    RESET_EMAIL_SENT = 'Reset email sent'
    PASSWORD_RESET_SUCCESS = 'Password successfully reset'
    LOGOUT_SUCCESS = 'Successful logout'

    # Ошибки
    INGREDIENTS_REQUIRED = 'Ingredient ids must be provided'
    USER_ALREADY_EXISTS = 'User already exists'
    EMAIL_ALREADY_EXISTS = 'User with such email already exists'
    REQUIRED_FIELDS_MISSING = 'Email, password and name are required fields'
    INCORRECT_LOGIN_DATA = 'email or password are incorrect'
    UNAUTHORIZED = 'You should be authorised'


class Flags:
    """Ключи (поля) для проверки тел ответов API"""
    SUCCESS = 'success'
    MESSAGE = 'message'
    ACCESS_TOKEN = 'accessToken'
    REFRESH_TOKEN = 'refreshToken'
    USER = 'user'
    ORDER = 'order'
    ORDERS = 'orders'
    NUMBER = 'number'
    TOTAL = 'total'
    TOTAL_TODAY = 'totalToday'


# --- Тестовые данные ---

EXISTING_PASSWORD = 'password2026'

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
