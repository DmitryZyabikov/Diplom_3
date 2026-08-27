"""Фикстуры для UI-тестов."""

import tempfile

import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from helpers import generate_email, generate_password, generate_name
from constants import LOGIN_URL

API_BASE_URL = "https://stellarburgers.education-services.ru/api"
REGISTER_API_URL = f"{API_BASE_URL}/auth/register"
DELETE_USER_API_URL = f"{API_BASE_URL}/auth/user"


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
def registered_user():
    """Создаёт пользователя через API и возвращает его данные.
    Удаляет пользователя после теста."""
    email = generate_email()
    password = generate_password()
    name = generate_name()

    payload = {"email": email, "password": password, "name": name}
    response = requests.post(REGISTER_API_URL, json=payload, timeout=15)
    response_json = response.json()
    access_token = response_json.get("accessToken")

    user_data = {
        "email": email,
        "password": password,
        "name": name,
        "access_token": access_token,
    }

    yield user_data

    if access_token:
        requests.delete(
            DELETE_USER_API_URL,
            headers={"Authorization": access_token},
            timeout=15
        )


@pytest.fixture
def logged_in_user(driver, registered_user):
    """Выполняет вход через UI под зарегистрированным пользователем."""
    driver.get(LOGIN_URL)

    wait = WebDriverWait(driver, 15)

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