"""Фикстуры для UI-тестов."""

import os
import tempfile

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from helpers import generate_email, generate_password, generate_name
from constants import MAIN_URL, REGISTER_URL


def _create_chrome_driver():
    """Создаёт драйвер Chrome."""
    options = ChromeOptions()
    driver = webdriver.Chrome(service=ChromeService(), options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver


def _create_firefox_driver():
    """Создаёт драйвер Firefox."""
    profile_dir = tempfile.mkdtemp()
    options = FirefoxOptions()
    options.profile = profile_dir
    service = FirefoxService()
    driver = webdriver.Firefox(service=service, options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    """Создаёт и уничтожает драйвер (Chrome или Firefox)."""
    if request.param == "chrome":
        driver = _create_chrome_driver()
    else:
        driver = _create_firefox_driver()

    yield driver

    driver.quit()


@pytest.fixture
def registered_user(driver):
    """Регистрирует нового пользователя и возвращает его данные."""
    email = generate_email()
    password = generate_password()
    name = generate_name()

    driver.get(REGISTER_URL)

    wait = WebDriverWait(driver, 15)

    name_input = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//fieldset[1]//input")))
    name_input.send_keys(name)

    email_input = driver.find_element(By.XPATH, "//fieldset[2]//input")
    email_input.send_keys(email)

    password_input = driver.find_element(By.XPATH, "//input[@type='password']")
    password_input.send_keys(password)

    register_button = driver.find_element(
        By.XPATH, "//button[text()='Зарегистрироваться']")
    register_button.click()

    wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//button[text()='Войти']")))

    return {"email": email, "password": password, "name": name}


@pytest.fixture
def logged_in_user(driver, registered_user):
    """Выполняет вход под зарегистрированным пользователем."""
    driver.get(MAIN_URL)

    wait = WebDriverWait(driver, 15)

    login_button = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[text()='Войти в аккаунт']")))
    login_button.click()

    email_input = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//input[@name='name']")))
    email_input.send_keys(registered_user["email"])

    password_input = driver.find_element(By.XPATH, "//input[@name='Пароль']")
    password_input.send_keys(registered_user["password"])

    login_btn = driver.find_element(By.XPATH, "//button[text()='Войти']")
    login_btn.click()

    wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//button[text()='Оформить заказ']")))

    return registered_user