"""Тесты основной функциональности."""

import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from constants import MAIN_URL, ORDER_FEED_URL


@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.story("Переход по клику на «Конструктор»")
    @allure.title("Переход в конструктор по клику на «Конструктор»")
    def test_navigate_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()

        main_page.click_order_feed()
        main_page.click_constructor()

        assert main_page.is_burger_title_displayed()

    @allure.story("Переход по клику на «Лента заказов»")
    @allure.title("Переход в ленту заказов по клику на «Лента Заказов»")
    def test_navigate_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()

        main_page.click_order_feed()

        order_feed_page = OrderFeedPage(driver)
        assert order_feed_page.is_order_feed_title_displayed()

    @allure.story("Всплывающее окно с деталями ингредиента")
    @allure.title("Клик на ингредиент открывает всплывающее окно с деталями")
    def test_ingredient_details_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()

        main_page.click_ingredient()

        assert main_page.is_ingredient_details_modal_displayed()

    @allure.story("Закрытие всплывающего окна с деталями")
    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()

        main_page.click_ingredient()
        main_page.close_modal()

        assert main_page.is_ingredient_details_modal_closed()

    @allure.story("Счётчик ингредиента при добавлении в заказ")
    @allure.title("При добавлении ингредиента в заказ счётчик увеличивается")
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()

        main_page.add_ingredient_to_order()

        counter = main_page.get_ingredient_counter()
        assert counter > 0