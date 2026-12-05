class Url:
    BASIC_URL = 'https://stellarburgers.education-services.ru'  # Базовый URL сервиса

    # Ингредиенты и заказы
    GET_INGREDIENTS = '/api/ingredients'  # Получение данных об ингредиентах
    CREATE_ORDER = '/api/orders'  # Создание заказа
    GET_USER_ORDERS = '/api/orders'  # Получить заказы конкретного пользователя
    GET_ALL_ORDERS = '/api/orders/all'  # Получить все заказы

    # Авторизация, регистрация и профиль пользователя
    REGISTER_USER = '/api/auth/register'  # Создание пользователя (регистрация)
    LOGIN_USER = '/api/auth/login'  # Авторизация пользователя
    LOGOUT_USER = '/api/auth/logout'  # Выход из системы
    REFRESH_TOKEN = '/api/auth/token'  # Обновление токена
    USER_DATA = '/api/auth/user'  # Получение, обновление (PATCH) и удаление (DELETE) данных пользователя

    # Восстановление и сброс пароля
    PASSWORD_RESET = '/api/password-reset'  # Запрос на восстановление пароля
    PASSWORD_RESET_CONFIRM = '/api/password-reset/reset'  # Сброс пароля (сохранение нового)
