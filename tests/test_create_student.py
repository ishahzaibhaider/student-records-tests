from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import add_student, find_row_by_roll


def test_can_create_new_student(driver, app_url, unique_roll):
    add_student(driver, app_url, "Test Student", unique_roll, "DevOps", 75)
    assert "/add" not in driver.current_url


def test_success_message_shown_after_create(driver, app_url, unique_roll):
    add_student(driver, app_url, "Success Tester", unique_roll, "DevOps", 80)
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".alert"))
    )
    alert = driver.find_element(By.CSS_SELECTOR, ".alert")
    assert "successfully" in alert.text.lower()


def test_new_student_appears_in_table(driver, app_url, unique_roll):
    add_student(driver, app_url, "Visible Student", unique_roll, "Cloud", 88)
    driver.get(app_url)
    row = find_row_by_roll(driver, unique_roll)
    assert row is not None, f"Student with roll {unique_roll} not found in table"
    assert "Visible Student" in row.text


def test_duplicate_roll_number_shows_error(driver, app_url, unique_roll):
    add_student(driver, app_url, "First", unique_roll, "DevOps", 70)
    driver.get(f"{app_url}/add")
    driver.find_element(By.ID, "name").send_keys("Second")
    driver.find_element(By.ID, "rollNumber").send_keys(unique_roll)
    driver.find_element(By.ID, "course").send_keys("DevOps")
    driver.find_element(By.ID, "marks").send_keys("60")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    error = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".alert-error"))
    )
    assert "already exists" in error.text.lower()
