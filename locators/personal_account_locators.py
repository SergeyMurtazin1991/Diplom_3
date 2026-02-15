# Локаторы для страницы личного кабинета.

from selenium.webdriver.common.by import By


class PersonalAccountLocators:
    # Локаторы страницы личного кабинета.
    
    ORDERS_HISTORY_BUTTON = (By.XPATH, "//a[contains(text(), 'История')] | //a[contains(text(), 'заказов')] | //a[contains(@href, 'order-history')]")
    HISTORY_ORDER_NUMBER = (By.XPATH, "//*[contains(@class, 'OrderHistory')]//p[contains(@class, 'text_type_digits-default') and starts-with(normalize-space(), '#')]")
    PROFILE_BUTTON = (By.XPATH, "//a[text()='Профиль'] | //a[contains(text(), 'Профиль')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]")
