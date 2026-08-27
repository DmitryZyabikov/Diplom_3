"""Класс главной страницы."""

import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from constants import MAIN_URL


class MainPage(BasePage):
    """Главная страница Stellar Burgers."""

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open(MAIN_URL)
        return self

    @allure.step("Кликнуть по кнопке «Конструктор»")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)
        return self

    @allure.step("Кликнуть по кнопке «Лента Заказов»")
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)
        return self

    @allure.step("Кликнуть по кнопке «Войти в аккаунт»")
    def click_login_button(self):
        self.click(MainPageLocators.LOGIN_BUTTON)
        return self

    @allure.step("Кликнуть по первому ингредиенту")
    def click_ingredient(self):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_ITEM)
        ingredients[0].click()
        return self

    @allure.step("Проверить, что заголовок «Соберите бургер» виден")
    def is_burger_title_displayed(self):
        return self.is_element_displayed(MainPageLocators.BURGER_TITLE)

    @allure.step("Проверить, что модальное окно с деталями ингредиента открыто")
    def is_ingredient_details_modal_displayed(self):
        return self.is_element_displayed(MainPageLocators.INGREDIENT_DETAILS_MODAL)

    @allure.step("Проверить, что модальное окно с деталями ингредиента закрыто")
    def is_ingredient_details_modal_closed(self):
        return self.wait_for_invisibility(MainPageLocators.INGREDIENT_DETAILS_MODAL)

    @allure.step("Закрыть модальное окно кликом по крестику")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)
        return self

    @allure.step("Получить счётчик ингредиента")
    def get_ingredient_counter(self):
        ingredient = self.find_elements(MainPageLocators.INGREDIENT_ITEM)[0]
        try:
            counter = ingredient.find_element(*MainPageLocators.INGREDIENT_COUNTER)
            return int(counter.text) if counter.text else 0
        except Exception:
            return 0

    @allure.step("Добавить ингредиент в заказ")
    def add_ingredient_to_order(self):
        from selenium.webdriver.common.by import By

        ingredient = self.find_elements(MainPageLocators.INGREDIENT_ITEM)[0]
        order_area = self.find_element(
            (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]"))

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);", ingredient
        )

        self.driver.execute_script("""
            var source = arguments[0];
            var target = arguments[1];

            function fireEvent(element, eventName, dataTransfer) {
                var event = new DragEvent(eventName, {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                element.dispatchEvent(event);
            }

            var dt = new DataTransfer();
            fireEvent(source, 'dragstart', dt);
            fireEvent(target, 'dragenter', dt);
            fireEvent(target, 'dragover', dt);
            fireEvent(target, 'drop', dt);
            fireEvent(source, 'dragend', dt);
        """, ingredient, order_area)

        return self

    @allure.step("Кликнуть по кнопке «Оформить заказ»")
    def click_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON)
        self.wait_for_visibility(MainPageLocators.ORDER_NUMBER_MODAL)
        return self

    @allure.step("Получить номер заказа из модального окна")
    def get_order_number(self):
        order_number_text = self.get_text(MainPageLocators.ORDER_NUMBER_MODAL)
        return int(order_number_text)