# Локаторы для страницы ленты заказов.

from selenium.webdriver.common.by import By


class OrdersFeedLocators:
    # Локаторы страницы ленты заказов.
    
    ORDER_ITEM = (By.XPATH, "//*[contains(@class, 'OrderHistory')] | //li[contains(@class, 'OrderHistory')]")
    FEED_ORDER_NUMBER = (By.XPATH, "//*[contains(@class, 'OrderHistory')]//p[contains(@class, 'text_type_digits-default') and starts-with(normalize-space(), '#')]")
    ORDER_MODAL = (By.XPATH, "//*[contains(@class, 'Modal') and contains(@class, 'container')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal') and contains(@class, 'close')] | //button[@aria-label='Закрыть'] | //button[contains(@class, 'close')]")
    
    # Счетчики
    ORDERS_STATS_SECTION = (By.XPATH, "//*[contains(@class, 'OrderFeed_ordersData')]")
    TOTAL_ORDERS_COUNT = (
        By.XPATH,
        "//div[contains(@class,'OrderFeed_ordersData')]"
        "//p[contains(translate(., 'ёЁ', 'еЕ'), 'Выполнено за все время')]"
        "/following-sibling::p[contains(@class,'text_type_digits-large')]"
    )
    TODAY_ORDERS_COUNT = (
        By.XPATH,
        "//div[contains(@class,'OrderFeed_ordersData')]"
        "//p[contains(translate(., 'ёЁ', 'еЕ'), 'Выполнено за сегодня')]"
        "/following-sibling::p[contains(@class,'text_type_digits-large')]"
    )
    
    # Заказы в работе
    IN_PROGRESS_SECTION = (By.XPATH, "//p[contains(text(), 'В работе')]/following-sibling::div | //*[contains(@class, 'OrderFeed')]//*[contains(text(), 'В работе')]/following-sibling::div")
    IN_PROGRESS_ORDER_NUMBER = (By.XPATH, "//*[contains(@class, 'OrderFeed')]//*[contains(@class, 'number')] | //*[contains(@class, 'OrderFeed')]//p[contains(@class, 'digits')]")
