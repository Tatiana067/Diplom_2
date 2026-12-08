class Url:
    BASIC_URL = 'https://stellarburgers.education-services.ru'  # Базовый URL сервиса

    # Заказы
    CREATE_ORDER = '/api/orders'  # Создание заказа

    # Авторизация, регистрация и профиль пользователя
    REGISTER_USER = '/api/auth/register'  # Создание пользователя (регистрация)
    LOGIN_USER = '/api/auth/login'  # Авторизация пользователя
    USER_DATA = '/api/auth/user'  # Удаление (DELETE) данных пользователя после теста
