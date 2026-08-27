"""Локаторы страницы ленты заказов."""

from selenium.webdriver.common.by import By


class OrderFeedLocators:
    ORDER_FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    ORDER_CARD = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem')]")
    ORDER_NUMBER = (By.XPATH, ".//p[contains(@class, 'text_type_digits-default')]")

    TOTAL_COUNTER = (By.XPATH, "//p[contains(@class, 'OrderFeed_number')][1]")
    TODAY_COUNTER = (By.XPATH, "//p[contains(@class, 'OrderFeed_number')][2]")

    IN_PROGRESS_SECTION = (By.XPATH, "//div[contains(@class, 'OrderFeed_ordersData')]")
    IN_PROGRESS_NUMBER = (By.XPATH, "//li[contains(@class, 'text_type_digits-default')]")