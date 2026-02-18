# Page Object для страницы входа.

import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    # Page Object страницы входа.
    
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = LoginPageLocators()
    
    @allure.step("Ввести email: {email}")
    def enter_email(self, email):
        # Ввести email.
        self.send_keys(self.locators.EMAIL_INPUT, email)
    
    @allure.step("Ввести пароль")
    def enter_password(self, password):
        # Ввести пароль.
        self.send_keys(self.locators.PASSWORD_INPUT, password)
    
    @allure.step("Нажать кнопку 'Войти'")
    def click_login_button(self):
        # Кликнуть на кнопку 'Войти'.
        self.click(self.locators.LOGIN_BUTTON)
    
    @allure.step("Нажать ссылку 'Зарегистрироваться'")
    def click_register_link(self):
        # Кликнуть на ссылку 'Зарегистрироваться'.
        self.click(self.locators.REGISTER_LINK)
    
    @allure.step("Нажать ссылку 'Восстановить пароль'")
    def click_forgot_password_link(self):
        # Кликнуть на ссылку 'Восстановить пароль'.
        self.click(self.locators.FORGOT_PASSWORD_LINK)
    
    @allure.step("Залогиниться пользователем {email}")
    def login(self, email, password):
        # Выполнить вход.
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()
        
        # Ждем редиректа после логина (уходим со страницы /login)
        wait = WebDriverWait(self.driver, 10)
        wait.until(lambda d: "/login" not in d.current_url)

    @allure.step("Дождаться страницы логина")
    def wait_for_login_page(self, timeout=10):
        # Дождаться страницы логина.
        self.wait_for_element_to_be_visible(self.locators.EMAIL_INPUT, timeout=timeout)
