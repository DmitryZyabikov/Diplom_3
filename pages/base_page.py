"""Базовый класс для всех страниц."""

import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Базовый класс для страниц."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step("Открыть страницу {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Найти элемент {locator}")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Найти элементы {locator}")
    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Кликнуть по элементу {locator}")
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввести текст в поле {locator}")
    def send_keys(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    @allure.step("Дождаться видимости элемента {locator}")
    def wait_for_visibility(self, locator, timeout=15):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Проверить, отображается ли элемент {locator}")
    def is_element_displayed(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except Exception:
            return False

    @allure.step("Дождаться, пока элемент станет невидимым {locator}")
    def wait_for_invisibility(self, locator, timeout=15):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Перетащить элемент {source} на элемент {target}")
    def drag_and_drop(self, source_locator, target_locator):
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)

        self.driver.execute_script("arguments[0].scrollIntoView(true);", source)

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
        """, source, target)

    @allure.step("Дождаться выполнения условия для текста в элементе {locator}")
    def wait_for_text_condition(self, locator, text, timeout=30):
        def condition(driver):
            element = driver.find_element(*locator)
            return text in element.text

        wait = WebDriverWait(self.driver, timeout)
        return wait.until(condition)