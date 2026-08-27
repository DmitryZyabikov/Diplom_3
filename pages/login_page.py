"""Класс страницы авторизации."""

import allure
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from constants import LOGIN_URL


class LoginPage(BasePage):
    """Страница авторизации Stellar Burgers."""

    @allure.step("Открыть страницу авторизации")
    def open_login_page(self):
        self.open(LOGIN_URL)
        return self

    @allure.step("Ввести email")
    def enter_email(self, email):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)
        return self

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        return self

    @allure.step("Нажать кнопку «Войти»")
    def click_login(self):
        self.click(LoginPageLocators.LOGIN_BUTTON)
        return self

    @allure.step("Выполнить вход с email и паролем")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
        return self

    @allure.step("Проверить, что заголовок «Вход» виден")
    def is_login_title_displayed(self):
        return self.is_element_displayed(LoginPageLocators.LOGIN_TITLE)