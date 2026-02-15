# Тесты для ленты заказов.

import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage
from pages.orders_feed_page import OrdersFeedPage
from pages.personal_account_page import PersonalAccountPage
from config.web_config import PAGE_PATHS
from tests.helpers import login_user, create_order


@allure.feature("Лента заказов")
class TestOrdersFeed:
    # Тесты для ленты заказов.
    
    @allure.story("Детали заказа")
    @allure.title("Клик на заказ открывает модальное окно")
    def test_order_modal_opens(self, driver):
        # Проверка, что клик на заказ открывает модальное окно с деталями.
        orders_feed_page = OrdersFeedPage(driver)
        orders_feed_page.open(PAGE_PATHS["feed"])
        
        orders_feed_page.click_order(0)
        
        assert orders_feed_page.is_order_modal_opened(), \
            "Модальное окно с деталями заказа не открылось"
    
    @allure.story("История заказов")
    @allure.title("Заказы из истории отображаются в ленте")
    def test_orders_from_history_in_feed(self, driver, test_user):
        # Проверка, что заказы пользователя из истории отображаются в ленте заказов.
        main_page = MainPage(driver)
        main_page.open()
        
        # Логинимся
        login_user(driver, test_user["email"], test_user["password"])

        # Создаем заказ
        create_order(driver, main_page)

        # Закрываем модальное окно заказа
        main_page.click(main_page.locators.MODAL_CLOSE_BUTTON)
        main_page.wait_for_element_to_disappear(main_page.locators.ORDER_MODAL)
        
        # Переходим в историю заказов
        main_page.click_personal_account()
        personal_account_page = PersonalAccountPage(driver)
        personal_account_page.wait_for_element_to_be_visible(personal_account_page.locators.ORDERS_HISTORY_BUTTON)
        personal_account_page.click_orders_history()

        wait = WebDriverWait(driver, 40)
        wait.until(lambda d: "order-history" in d.current_url)
        wait.until(lambda d: len(personal_account_page.get_history_order_numbers()) > 0)

        history_numbers = personal_account_page.get_history_order_numbers()
        assert history_numbers, "История заказов пуста"
        order_number = history_numbers[0]

        # Переходим в ленту заказов
        main_page.click_orders_feed()
        orders_feed_page = OrdersFeedPage(driver)
        orders_feed_page.wait_for_element_to_be_visible(orders_feed_page.locators.ORDER_ITEM)

        wait.until(lambda d: order_number in orders_feed_page.get_feed_order_numbers())
        feed_numbers = orders_feed_page.get_feed_order_numbers()

        assert order_number in feed_numbers, \
            f"Заказ {order_number} не найден в ленте заказов: {feed_numbers}"
    
    @allure.story("Счетчики заказов")
    @allure.title("Счетчик выполнено за все время увеличивается")
    def test_total_orders_counter_increases(self, driver, test_user):
        # Проверка, что счетчик 'Выполнено за все время' увеличивается при создании заказа.
        orders_feed_page = OrdersFeedPage(driver)
        orders_feed_page.open(PAGE_PATHS["feed"])
        
        initial_count = orders_feed_page.get_total_orders_count()
        
        # Создаем заказ
        main_page = MainPage(driver)
        login_user(driver, test_user["email"], test_user["password"])
        
        create_order(driver, main_page)
        
        # Закрываем модальное окно заказа
        main_page.click(main_page.locators.MODAL_CLOSE_BUTTON)
        main_page.wait_for_element_to_disappear(main_page.locators.ORDER_MODAL)
        
        # Проверяем счетчик
        orders_feed_page.open(PAGE_PATHS["feed"])
        wait = WebDriverWait(driver, 20)
        wait.until(lambda d: orders_feed_page.get_total_orders_count() > initial_count)
        new_count = orders_feed_page.get_total_orders_count()
        
        assert new_count > initial_count, \
            "Счетчик 'Выполнено за все время' не увеличился"
    
    @allure.story("Счетчики заказов")
    @allure.title("Счетчик выполнено за сегодня увеличивается")
    def test_today_orders_counter_increases(self, driver, test_user):
        # Проверка, что счетчик 'Выполнено за сегодня' увеличивается при создании заказа.
        orders_feed_page = OrdersFeedPage(driver)
        orders_feed_page.open(PAGE_PATHS["feed"])
        
        initial_count = orders_feed_page.get_today_orders_count()
        
        # Создаем заказ
        main_page = MainPage(driver)
        login_user(driver, test_user["email"], test_user["password"])
        
        create_order(driver, main_page)
        
        # Закрываем модальное окно заказа
        main_page.click(main_page.locators.MODAL_CLOSE_BUTTON)
        main_page.wait_for_element_to_disappear(main_page.locators.ORDER_MODAL)
        
        # Проверяем счетчик
        orders_feed_page.open(PAGE_PATHS["feed"])
        wait = WebDriverWait(driver, 20)
        wait.until(lambda d: orders_feed_page.get_today_orders_count() > initial_count)
        new_count = orders_feed_page.get_today_orders_count()
        
        assert new_count > initial_count, \
            "Счетчик 'Выполнено за сегодня' не увеличился"
    
    @allure.story("Заказы в работе")
    @allure.title("Номер заказа появляется в разделе в работе")
    def test_order_in_progress(self, driver, test_user):
        # Проверка, что номер заказа появляется в разделе 'В работе' после оформления.
        orders_feed_page = OrdersFeedPage(driver)
        orders_feed_page.open(PAGE_PATHS["feed"])
        
        # Создаем заказ
        main_page = MainPage(driver)
        login_user(driver, test_user["email"], test_user["password"])
        
        create_order(driver, main_page)
        
        # Закрываем модальное окно заказа
        main_page.click(main_page.locators.MODAL_CLOSE_BUTTON)
        main_page.wait_for_element_to_disappear(main_page.locators.ORDER_MODAL)
        
        # Получаем номер заказа из истории
        main_page.click_personal_account()
        personal_account_page = PersonalAccountPage(driver)
        personal_account_page.wait_for_element_to_be_visible(personal_account_page.locators.ORDERS_HISTORY_BUTTON)
        personal_account_page.click_orders_history()

        wait = WebDriverWait(driver, 20)
        wait.until(lambda d: "order-history" in d.current_url)
        wait.until(lambda d: len(personal_account_page.get_history_order_numbers()) > 0)
        history_numbers = personal_account_page.get_history_order_numbers()
        assert history_numbers, "История заказов пуста"
        order_number = history_numbers[0]

        # Проверяем в разделе "В работе"
        orders_feed_page.open(PAGE_PATHS["feed"])
        
        # Ждем появления заказа в разделе "В работе"
        wait = WebDriverWait(driver, 20)
        wait.until(lambda d: order_number in orders_feed_page.get_in_progress_orders())
        
        in_progress_orders = orders_feed_page.get_in_progress_orders()
        
        # Проверяем, что наш заказ появился в работе
        assert order_number in in_progress_orders, \
            f"Заказ {order_number} не найден в разделе 'В работе'. Текущие заказы: {in_progress_orders}"
