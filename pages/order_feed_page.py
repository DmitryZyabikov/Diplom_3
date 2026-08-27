"""Класс страницы ленты заказов."""

import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators
from constants import ORDER_FEED_URL


class OrderFeedPage(BasePage):
    """Страница ленты заказов Stellar Burgers."""

    @allure.step("Открыть страницу ленты заказов")
    def open_order_feed(self):
        self.open(ORDER_FEED_URL)
        self.wait_for_visibility(OrderFeedLocators.ORDER_FEED_TITLE)
        return self

    @allure.step("Проверить, что заголовок «Лента заказов» виден")
    def is_order_feed_title_displayed(self):
        return self.is_element_displayed(OrderFeedLocators.ORDER_FEED_TITLE)

    @allure.step("Получить значение счётчика «Выполнено за всё время»")
    def get_total_counter(self):
        self.wait_for_visibility(OrderFeedLocators.TOTAL_COUNTER)
        return int(self.get_text(OrderFeedLocators.TOTAL_COUNTER))

    @allure.step("Получить значение счётчика «Выполнено за сегодня»")
    def get_today_counter(self):
        self.wait_for_visibility(OrderFeedLocators.TODAY_COUNTER)
        return int(self.get_text(OrderFeedLocators.TODAY_COUNTER))

    @allure.step("Дождаться появления номера заказа в разделе «В работе»")
    def wait_for_order_in_progress(self, order_number, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(
            lambda d: str(order_number) in self.get_text(
                OrderFeedLocators.IN_PROGRESS_SECTION
            )
        )
        return self

    @allure.step("Получить номера заказов в разделе «В работе»")
    def get_in_progress_numbers(self):
        return self.get_text(OrderFeedLocators.IN_PROGRESS_SECTION)