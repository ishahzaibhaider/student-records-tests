from selenium.webdriver.common.by import By


def test_add_page_has_name_field(driver, app_url):
    driver.get(f"{app_url}/add")
    el = driver.find_element(By.ID, "name")
    assert el.get_attribute("required") is not None


def test_add_page_has_roll_number_field(driver, app_url):
    driver.get(f"{app_url}/add")
    el = driver.find_element(By.ID, "rollNumber")
    assert el.get_attribute("required") is not None


def test_add_page_has_course_field(driver, app_url):
    driver.get(f"{app_url}/add")
    el = driver.find_element(By.ID, "course")
    assert el.get_attribute("required") is not None


def test_add_page_has_marks_field_with_min_max(driver, app_url):
    driver.get(f"{app_url}/add")
    el = driver.find_element(By.ID, "marks")
    assert el.get_attribute("min") == "0"
    assert el.get_attribute("max") == "100"


def test_cancel_button_returns_to_home(driver, app_url):
    driver.get(f"{app_url}/add")
    driver.find_element(By.LINK_TEXT, "Cancel").click()
    assert driver.current_url.rstrip("/") == app_url.rstrip("/")
