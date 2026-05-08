import os
import time
import uuid
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

APP_URL = os.getenv("APP_URL", "http://localhost:3000").rstrip("/")
SELENIUM_URL = os.getenv("SELENIUM_URL", "http://localhost:4444/wd/hub")


@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,800")

    drv = webdriver.Remote(command_executor=SELENIUM_URL, options=options)
    drv.implicitly_wait(5)
    yield drv
    drv.quit()


@pytest.fixture
def app_url():
    return APP_URL


@pytest.fixture
def unique_roll():
    return f"T-{uuid.uuid4().hex[:8].upper()}"


def add_student(driver, base_url, name, roll, course, marks):
    driver.get(f"{base_url}/add")
    driver.find_element(By.ID, "name").send_keys(name)
    driver.find_element(By.ID, "rollNumber").send_keys(roll)
    driver.find_element(By.ID, "course").send_keys(course)
    driver.find_element(By.ID, "marks").send_keys(str(marks))
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    WebDriverWait(driver, 10).until(EC.url_contains("/"))


def find_row_by_roll(driver, roll):
    rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
    for row in rows:
        if roll in row.text:
            return row
    return None
