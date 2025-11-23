from selenium.webdriver.common.by import By

class OrderFeedPageLocators:

    # "Лента заказов" в хедере
    HEADER_FEED_ORDERS = (By.XPATH, "//h1[text()='Лента заказов']")

    # лента заказов
    ORDER_FEED = (By.CSS_SELECTOR, "li.OrderHistory_listItem__2x95r.mb-6")

    # заказ из ленты
    ORDER_FROM_ORDER_FEED = (By.CLASS_NAME, "OrderHistory_listItem__2x95r")

    # Выполнено за всё время
    COUNTER_TOTAL_ORDERS_ALL_TIME = (By.XPATH, "//div[p[text()='Выполнено за все время:']]/p[contains(@class, 'OrderFeed_number')]")

    # Выполнено за сегодня
    COUNTER_TOTAL_ORDERS_TODAY = (By.XPATH, "//div[p[text()='Выполнено за сегодня:']]/p[contains(@class, 'OrderFeed_number')]")

    # В работе
    ORDERS_IN_WORK = (By.XPATH, "//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']/li[@class='text text_type_digits-default mb-2']")