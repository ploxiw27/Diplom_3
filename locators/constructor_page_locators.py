from selenium.webdriver.common.by import By


class ConstructorPageLocators:
# Меню конструктора
    # "Булки"
    BUNS = (By.XPATH, '//span[text()="Булки"]/parent::div')

    # "Соусы"
    SAUCES = (By.XPATH, '//span[text()="Соусы"]/parent::div')

    # "Начинки"
    FILLINGS = (By.XPATH, '//span[text()="Начинки"]/parent::div')

    # "Соберите бургер"
    TITLE_ASSEMBLE_THE_BURGER = (By.XPATH, ".//h1")

    # Корзина ингредиентов
    BURGER_CONSTRUCTOR_BASKET = (By.XPATH, "//ul[@class='BurgerConstructor_basket__list__l9dp_']")

    # Булка R2-D3 в Корзине
    INGREDIENT_R2_D3_BUN_IN_BASKET_CONSTRUCTOR = (By.XPATH, '//span[text()="Флюоресцентная булка R2-D3 (верх)"]')

    # "Оформить заказ"
    BUTTON_PLACE_ORDER = (By.XPATH, ".//button[text()='Оформить заказ']")

    # Флюоресцентная булка R2-D3
    INGREDIENT_R2_D3_BUN_LOCATOR = (By.XPATH, './/*[text()="Флюоресцентная булка R2-D3"]')

    # Счетчик ингредиента
    INGREDIENT_COUNTER = (By.XPATH, './/*[@class="counter_counter__num__3nue1"]')

    # МОДАЛЬНОЕ ОКНО

    PROPERTIES_MODAL_WINDOW = (By.CSS_SELECTOR, "section.Modal_modal_opened__3ISw4")

    CLOSED_CONSTRUCTOR_MODAL_WINDOW = (By.CSS_SELECTOR, "section.Modal_modal__P3_V5")

    INGREDIENT_DETAILS_MODAL_WINDOW = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title') and text()='Детали ингредиента']")

    # "Крестик"
    BUTTON_CLOSE_MODAL_WINDOW = (By.XPATH, ".//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']")

    # Название булки Флюоресцентная булка R2-D3
    INGREDIENT_R2_D3_NAME_BUN_MODAL_WINDOW = (By.XPATH, "//p[@class='text text_type_main-medium mb-8']")

    # Текст идентификатор заказа
    TEXT_INDICATOR_ORDER_MODAL_WINDOW = (By.XPATH, "//p[contains(text(), 'идентификатор заказа')]")

    # Номер заказа
    NUMBER_ORDER_MODAL_WINDOW = (By.XPATH, "//h2[contains(@class, 'text text_type_digits-large mb-8')]")