import allure

from locators.order_feed_page_locators import OrderFeedPageLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    @allure.step('Получение значения счётчика в ленте заказов за «ВСЕ ВРЕМЯ»')
    def get_counter_value_increases_completed_total(self):
        return self.get_text_from_element(OrderFeedPageLocators.COUNTER_TOTAL_ORDERS_ALL_TIME)

    @allure.step('Получение значения счётчика в ленте заказов за «ЗА СЕГОДНЯ»')
    def get_counter_value_increases_completed_total_today(self):
        counter_text= self.get_text_from_element(OrderFeedPageLocators.COUNTER_TOTAL_ORDERS_TODAY)
        return int(counter_text.strip())

    @allure.step("Обновление страницы ленты заказов и ожидание загрузки")
    def refresh_feed_of_orders_page_and_wait(self):
        self.refresh_page_and_wait(OrderFeedPageLocators.HEADER_FEED_ORDERS)

    @allure.step("Проверяем наличие номера заказа в разделе 'В работе' в 'Ленте заказов'")
    def check_order_number_in_progress_section_inside_order_feed(self, order_identifier):
        orders_element = self.get_element(OrderFeedPageLocators.ORDERS_IN_WORK)

        if orders_element is not None:
            actual_orders_text = orders_element.text.strip()
            order_lines = actual_orders_text.split('\n')

            for line in order_lines:
                if order_identifier in line:
                    return True
            return False
        else:
            raise ValueError(f"Элемент с локатором {OrderFeedPageLocators.ORDERS_IN_WORK} не найден.")