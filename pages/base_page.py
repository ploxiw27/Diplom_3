import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from seletools.actions import drag_and_drop

from locators.base_page_locators import BasePageLocators
from locators.constructor_page_locators import ConstructorPageLocators
from locators.order_feed_page_locators import OrderFeedPageLocators


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)


    @allure.step('Открыть страницу')
    def open_page(self, url):
        self.driver.get(url)
        self.wait.until(EC.url_contains(url))
        is_loaded = self.driver.execute_script("return document.readyState") == "complete"

        if not is_loaded:
            raise Exception(f"Страница {url} не загрузилась полностью.")

    @allure.step('Поиск элемента на странице')
    def find_element(self, locator):
        return self.wait.until(expected_conditions.presence_of_element_located(locator))


    @allure.step('Ожидание видимости элемента на странице')
    def wait_for_visible_element(self, locator):
        elements = self.driver.find_elements(*locator)

        if elements:
            self.wait.until(expected_conditions.visibility_of(elements[0]))
            return elements[0]
        else:
            return None


    @allure.step('Ожидание кликабельности элемента на странице')
    def wait_for_clickable_element(self, locator):
        elements = self.driver.find_elements(*locator)

        if elements:
            clickable_element = self.wait.until(expected_conditions.element_to_be_clickable(elements[0]))
            return clickable_element
        else:
            return None

    @allure.step('Скроллинг до элемента на странице')
    def scroll_to_element(self, locator):
        elements = self.driver.find_elements(*locator)

        if elements:
            element = elements[0]
            self.driver.execute_script("arguments[0].scrollIntoView();", element)
            self.wait.until(
                expected_conditions.element_to_be_clickable(element))
            return element
        else:
            return None


    @allure.step('Клик по элементу на странице')
    def click_to_element_by_script(self, locator):
        element = self.wait_for_visible_element(locator)
        self.driver.execute_script("arguments[0].click();", element)


    @allure.step('Скролл до элемента, клик по нему через JS: {locator}')
    def scroll_and_click(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))
        self.wait.until(EC.element_to_be_clickable(locator))
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Скролл до элемента {element}')
    def find_and_focus_by_script(self, element):
        self.wait.until(EC.presence_of_element_located(element))
        element_to_focus = self.driver.find_element(*element)
        self.driver.execute_script("arguments[0].scrollIntoView();", element_to_focus)
        self.wait.until(EC.element_to_be_clickable(element))

    @allure.step('Получение элемента с локатором {element}')
    def get_element(self, element: tuple):
        self.find_and_focus_by_script(element=element)
        return self.driver.find_element(*element)


    @allure.step('Получение текст из элемента')
    def get_text_from_element(self, locator):
        return self.find_element(locator).text


    @allure.step('Очистка, вставка текста в поле')
    def set_text_in_element(self, locator, text):
        element = self.wait_for_clickable_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Обновление страницу и ожидание загрузки")
    def refresh_page_and_wait(self, locator):
        self.driver.refresh()
        self.wait.until(expected_conditions.presence_of_element_located(locator))


    @allure.step('Проверка Url')
    def check_to_url(self):
        return self.driver.current_url

    @allure.step('Перетащить элемент drag-and-drop')
    def drag_and_drop_element(self, locator_from, locator_to):
        source = self.wait_for_visible_element(locator_from)
        target = self.wait_for_visible_element(locator_to)
        with allure.step(f'Перенести из {source} в {target}'):
            drag_and_drop(self.driver, source, target)

    @allure.step('Нажать кнопку "Лента Заказов" в хедере и дождаться загрузки страницы')
    def click_button_feed_of_orders_in_header(self):
        self.scroll_and_click(BasePageLocators.ORDER_FEED_BUTTON)
        self.find_element(OrderFeedPageLocators.HEADER_FEED_ORDERS)

    @allure.step('Ожидание загрузки страницы "Конструктор"')
    def wait_for_constructor_page(self):
        self.find_element(ConstructorPageLocators.TITLE_ASSEMBLE_THE_BURGER)

    @allure.step("Ожидать, пока номер заказа обновится с 9999 на актуальный")
    def wait_for_real_order_number(self, locator):
        self.wait.until(
            lambda driver: (
                    (text := self.find_element(locator).text.replace(" ", "").strip()).isdigit()
                    and text != "9999"
            ),
            message="Номер заказа не обновился с 9999 на реальный"
        )