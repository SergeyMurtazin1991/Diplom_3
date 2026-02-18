# Page Object для страницы ленты заказов.

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.orders_feed_locators import OrdersFeedLocators


class OrdersFeedPage(BasePage):
    # Page Object страницы ленты заказов.
    
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = OrdersFeedLocators()
    
    @allure.step("Кликнуть по заказу в ленте (index={order_index})")
    def click_order(self, order_index=0):
        # Кликнуть на заказ.
        orders = self.find_elements(self.locators.ORDER_ITEM)
        if orders and order_index < len(orders):
            # Скроллим к элементу и кликаем
            self.driver.execute_script("arguments[0].scrollIntoView(true);", orders[order_index])
            try:
                orders[order_index].click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", orders[order_index])
            
            # Ждем либо перехода на /feed/{order_id}, либо появления модального окна
            wait = WebDriverWait(self.driver, 10)
            wait.until(lambda d: "/feed/" in d.current_url and d.current_url != self.base_url + "/feed" or 
                      EC.presence_of_element_located(self.locators.ORDER_MODAL)(d))

    @allure.step("Получить номера заказов из ленты")
    def get_feed_order_numbers(self):
        # Получить список номеров заказов в ленте.
        elements = self.driver.find_elements(*self.locators.FEED_ORDER_NUMBER)
        orders = []
        for elem in elements:
            text = elem.text.strip()
            if text:
                digits = "".join(filter(str.isdigit, text))
                if digits:
                    orders.append(int(digits))
        return orders
    
    @allure.step("Проверить, что модальное окно заказа открыто")
    def is_order_modal_opened(self):
        # Проверить, открыто ли модальное окно заказа.
        # На странице /feed/{order_id} модальное окно может быть всегда видимым
        wait = WebDriverWait(self.driver, 5)
        try:
            # Проверяем наличие модального окна или переход на страницу деталей заказа
            if "/feed/" in self.driver.current_url and self.driver.current_url != self.base_url + "/feed":
                # На странице деталей заказа модальное окно должно быть видимым
                wait.until(EC.presence_of_element_located(self.locators.ORDER_MODAL))
                return True
            else:
                # На странице ленты проверяем видимость модального окна
                return self.is_element_visible(self.locators.ORDER_MODAL, timeout=5)
        except:
            return False
    
    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        # Закрыть модальное окно заказа.
        self.click(self.locators.MODAL_CLOSE_BUTTON)
        # Ждем закрытия модального окна
        self.wait_for_element_to_disappear(self.locators.ORDER_MODAL)
    
    @allure.step("Получить счетчик 'Выполнено за все время'")
    def get_total_orders_count(self):
        # Получить счетчик 'Выполнено за все время'.
        try:
            self.wait_for_element_to_be_visible(self.locators.ORDERS_STATS_SECTION, timeout=10)
            text = self.get_text(self.locators.TOTAL_ORDERS_COUNT, timeout=5)
            return int(text) if text else 0
        except Exception:
            return 0
    
    @allure.step("Получить счетчик 'Выполнено за сегодня'")
    def get_today_orders_count(self):
        # Получить счетчик 'Выполнено за сегодня'.
        try:
            self.wait_for_element_to_be_visible(self.locators.ORDERS_STATS_SECTION, timeout=10)
            text = self.get_text(self.locators.TODAY_ORDERS_COUNT, timeout=5)
            return int(text) if text else 0
        except Exception:
            return 0
    
    @allure.step("Получить список заказов в работе")
    def get_in_progress_orders(self):
        # Получить список номеров заказов в работе.
        try:
            # Ищем заказы в разделе "В работе" напрямую
            # Используем более широкий поиск, чтобы найти все возможные номера заказов
            order_elements = self.driver.find_elements(By.XPATH, 
                "//*[contains(@class, 'OrderFeed')]//*[contains(@class, 'number')] | "
                "//*[contains(@class, 'OrderFeed')]//p[contains(@class, 'digits')] | "
                "//*[contains(text(), 'В работе')]/following::*[contains(@class, 'number')] | "
                "//*[contains(text(), 'В работе')]/following::p[contains(@class, 'digits')]"
            )
            
            orders = []
            for elem in order_elements:
                text = elem.text.strip()
                if text:
                    try:
                        order_num = int(''.join(filter(str.isdigit, text)))
                        if order_num > 0:
                            orders.append(order_num)
                    except:
                        pass
            
            return orders
        except Exception:
            return []
    
    @allure.step("Проверить, что заказ {order_number} в работе")
    def is_order_in_progress(self, order_number):
        # Проверить, есть ли заказ в разделе 'В работе'.
        orders = self.get_in_progress_orders()
        return order_number in orders

    @allure.step("Дождаться загрузки ленты заказов")
    def wait_for_feed_loaded(self, timeout=10):
        # Дождаться загрузки ленты заказов.
        self.wait_for_element_to_be_visible(self.locators.ORDER_ITEM, timeout=timeout)

    @allure.step("Дождаться появления заказа {order_number} в ленте")
    def wait_for_order_in_feed(self, order_number, timeout=20):
        # Дождаться появления заказа в ленте.
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda d: order_number in self.get_feed_order_numbers())

    @allure.step("Дождаться появления заказа {order_number} в работе")
    def wait_for_order_in_progress(self, order_number, timeout=20):
        # Дождаться появления заказа в разделе "В работе".
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda d: order_number in self.get_in_progress_orders())

    @allure.step("Дождаться роста счетчика 'Выполнено за все время' от {initial_count}")
    def wait_for_total_orders_count_greater(self, initial_count, timeout=20):
        # Дождаться роста счетчика 'Выполнено за все время'.
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda d: self.get_total_orders_count() > initial_count)

    @allure.step("Дождаться роста счетчика 'Выполнено за сегодня' от {initial_count}")
    def wait_for_today_orders_count_greater(self, initial_count, timeout=40):
        # Дождаться роста счетчика 'Выполнено за сегодня'.
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda d: self.get_today_orders_count() > initial_count)
