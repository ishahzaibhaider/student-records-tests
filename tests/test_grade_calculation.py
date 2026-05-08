from selenium.webdriver.common.by import By

from conftest import add_student, find_row_by_roll


def _grade_for(driver, app_url, roll, name, marks):
    add_student(driver, app_url, name, roll, "DevOps", marks)
    driver.get(app_url)
    row = find_row_by_roll(driver, roll)
    assert row is not None, f"Row for {roll} not found"
    return row.find_element(By.CSS_SELECTOR, ".grade").text.strip()


def test_grade_a_plus_for_marks_95(driver, app_url, unique_roll):
    assert _grade_for(driver, app_url, unique_roll, "Top Student", 95) == "A+"


def test_grade_b_for_marks_75(driver, app_url, unique_roll):
    assert _grade_for(driver, app_url, unique_roll, "Average Student", 75) == "B"


def test_grade_f_for_marks_30(driver, app_url, unique_roll):
    assert _grade_for(driver, app_url, unique_roll, "Struggling Student", 30) == "F"
