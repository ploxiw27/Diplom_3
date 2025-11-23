import allure

from pages.constructor_page import ConstructorPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage


class TestOrderFeedSection:

    @allure.title('Проверка увеличения счётчика «Выполнено за всё время» при создании заказа')
    def test_completed_total_counter_when_created_an_order(self, driver, random_user):
        email, password = random_user
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.fill_authorize_form_and_click_enter(email, password)
        login_page.click_button_feed_of_orders_in_header()

        order_feed_page = OrderFeedPage(driver)
        counter_before = order_feed_page.get_counter_value_increases_completed_total()

        constructor_page = ConstructorPage(driver)
        constructor_page.click_button_constructor_in_header()
        constructor_page.drag_and_drop_and_verify_r2_d3()
        constructor_page.click_create_order_button()
        constructor_page.click_button_close_modal_window()
        constructor_page.click_button_feed_of_orders_in_header()

        order_feed_page.refresh_feed_of_orders_page_and_wait()
        counter_after = order_feed_page.get_counter_value_increases_completed_total()

        assert counter_before < counter_after

    @allure.title('Проверка увеличения счётчика «Выполнено за сегодня» при создании нового заказа')
    def test_completed_today_counter_when_creating_a_new_order(self, driver, random_user):
        email, password = random_user
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.fill_authorize_form_and_click_enter(email, password)
        login_page.click_button_feed_of_orders_in_header()

        order_feed_page = OrderFeedPage(driver)
        counter_before = int(order_feed_page.get_counter_value_increases_completed_total_today())

        constructor_page = ConstructorPage(driver)
        constructor_page.click_button_constructor_in_header()
        constructor_page.drag_and_drop_and_verify_r2_d3()
        constructor_page.click_create_order_button()
        constructor_page.click_button_close_modal_window()
        constructor_page.click_button_feed_of_orders_in_header()

        order_feed_page.refresh_feed_of_orders_page_and_wait()
        counter_after = order_feed_page.get_counter_value_increases_completed_total_today()

        assert counter_before < counter_after


    @allure.title('Проверка номера заказа в разделе «В работе» после оформления заказа')
    def test_order_number_in_the_in_progress_section_after_placing_an_order(self, driver, random_user):
        email, password = random_user
        login_page = LoginPage(driver)

        login_page.open_login_page()
        login_page.fill_authorize_form_and_click_enter(email, password)

        constructor_page = ConstructorPage(driver)

        constructor_page.drag_and_drop_and_verify_r2_d3()
        constructor_page.click_create_order_button()

        order_identifier = constructor_page.get_number_of_order()
        assert order_identifier

        constructor_page.click_button_close_modal_window()
        constructor_page.click_button_feed_of_orders_in_header()

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.refresh_feed_of_orders_page_and_wait()

        assert order_feed_page.check_order_number_in_progress_section_inside_order_feed(order_identifier)