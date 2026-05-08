from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import add_student, find_row_by_roll


def test_can_delete_student(driver, app_url, unique_roll):
    add_student(driver, app_url, "To Be Deleted", unique_roll, "DevOps", 65)
    driver.get(app_url)

    row = find_row_by_roll(driver, unique_roll)
    assert row is not None, "Student should exist before delete"

    # The delete form has an inline JS confirm; suppress it before clicking
    driver.execute_script("window.confirm = function(){ return true; };")
    row.find_element(By.CSS_SELECTOR, "button.btn-danger").click()

    WebDriverWait(driver, 5).until(
        EC.url_contains("message=Student+deleted")
    )
    assert find_row_by_roll(driver, unique_roll) is None


def test_delete_shows_confirmation_message(driver, app_url, unique_roll):
    add_student(driver, app_url, "Delete Confirm", unique_roll, "DevOps", 70)
    driver.get(app_url)
    row = find_row_by_roll(driver, unique_roll)
    driver.execute_script("window.confirm = function(){ return true; };")
    row.find_element(By.CSS_SELECTOR, "button.btn-danger").click()
    alert = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".alert"))
    )
    assert "deleted" in alert.text.lower()
