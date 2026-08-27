"""Тесты раздела «Лента заказов»."""

import allure

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from constants import MAIN_URL


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.story("Счётчик «Выполнено за всё время»")
    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_counter_increases(self, logged_in_user, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_order_feed()
        total_before = order_feed_page.get_total_counter()

        driver.get(MAIN_URL)
        main_page = MainPage(driver)
        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        main_page.close_modal()

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_order_feed()
        total_after = order_feed_page.get_total_counter()

        assert total_after > total_before

    @allure.story("Счётчик «Выполнено за сегодня»")
    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_counter_increases(self, logged_in_user, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_order_feed()
        today_before = order_feed_page.get_today_counter()

        driver.get(MAIN_URL)
        main_page = MainPage(driver)
        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        main_page.close_modal()

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_order_feed()
        today_after = order_feed_page.get_today_counter()

        assert today_after > today_before

    @allure.story("Номер заказа в разделе «В работе»")
    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_in_progress(self, logged_in_user, driver):
        driver.get(MAIN_URL)
        main_page = MainPage(driver)
        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        order_number = main_page.get_order_number()
        main_page.close_modal()

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_order_feed()
        order_feed_page.wait_for_order_in_progress(order_number)

        in_progress = order_feed_page.get_in_progress_numbers()
        assert str(order_number) in in_progress