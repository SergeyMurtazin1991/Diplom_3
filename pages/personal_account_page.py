# Page Object для страницы личного кабинета.

import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.personal_account_locators import PersonalAccountLocators


class PersonalAccountPage(BasePage):
    # Page Object страницы личного кабинета.
    
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = PersonalAccountLocators()
    
    @allure.step("Перейти в историю заказов")
    def click_orders_history(self):
        # Кликнуть на раздел 'История заказов'.
        self.click(self.locators.ORDERS_HISTORY_BUTTON)

    @allure.step("Получить номера заказов из истории")
    def get_history_order_numbers(self):
        # Получить список номеров заказов в истории.
        elements = self.driver.find_elements(*self.locators.HISTORY_ORDER_NUMBER)
        orders = []
        for elem in elements:
            text = elem.text.strip()
            if text:
                digits = "".join(filter(str.isdigit, text))
                if digits:
                    orders.append(int(digits))
        return orders
    
    @allure.step("Перейти в профиль")
    def click_profile(self):
        # Кликнуть на раздел 'Профиль'.
        self.click(self.locators.PROFILE_BUTTON)
    
    @allure.step("Выйти из аккаунта")
    def click_logout(self):
        # Кликнуть на кнопку 'Выход'.
        self.click(self.locators.LOGOUT_BUTTON)
    
    @allure.step("Проверить, что открыта страница профиля")
    def is_on_profile_page(self):
        # Проверить, что находимся на странице профиля.
        # Проверяем URL или наличие элемента "Профиль"
        wait = WebDriverWait(self.driver, 10)
        try:
            # Проверяем URL
            if "/account" in self.driver.current_url:
                return True
            
            # Проверяем наличие элемента "Профиль"
            element = wait.until(EC.presence_of_element_located(self.locators.PROFILE_BUTTON))
            return element is not None and element.is_displayed()
        except:
            return False

    @allure.step("Дождаться страницы профиля")
    def wait_for_profile_page(self, timeout=10):
        # Дождаться страницы профиля.
        self.wait_for_url_contains("/account", timeout=timeout)

    @allure.step("Дождаться страницы истории заказов")
    def wait_for_orders_history_page(self, timeout=10):
        # Дождаться страницы истории заказов.
        self.wait_for_url_contains("order-history", timeout=timeout)

    @allure.step("Дождаться, что история заказов не пуста")
    def wait_for_history_has_orders(self, timeout=20):
        # Дождаться появления заказов в истории.
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda d: len(self.get_history_order_numbers()) > 0)
