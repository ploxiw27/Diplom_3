URL_MAIN_PAGE = "https://stellarburgers.education-services.ru/"       # Главная страница


class Urls:
    LOGIN_PAGE = f"{URL_MAIN_PAGE}login" #  Авторизация
    PERSONAL_ACCOUNT_PAGE = f"{URL_MAIN_PAGE}account/profile"      #  Личный кабинет
    ORDERS_HISTORY_PAGE = f"{URL_MAIN_PAGE}account/order-history"  #  История заказов
    FEED_OF_ORDERS_PAGE = f"{URL_MAIN_PAGE}feed"                   #  Лента заказов


class Endpoints:
    CREATE_USER = f"{URL_MAIN_PAGE}api/auth/register"            # регистрация пользователя
    DELETE_USER = f"{URL_MAIN_PAGE}api/auth/user"                # удаление пользователя
    LOGIN_USER = f"{URL_MAIN_PAGE}api/auth/login"                # авторизация пользователя
    INGREDIENTS_INFO = f"{URL_MAIN_PAGE}api/ingredients"          # для получения данных об ингредиентах