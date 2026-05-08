from selenium.webdriver.common.by import By


def test_homepage_loads_successfully(driver, app_url):
    driver.get(app_url)
    assert "Student" in driver.page_source or "student" in driver.page_source


def test_homepage_has_all_students_header(driver, app_url):
    driver.get(app_url)
    header = driver.find_element(By.CSS_SELECTOR, ".card-header h2")
    assert "All Students" in header.text


def test_homepage_has_add_student_button(driver, app_url):
    driver.get(app_url)
    btn = driver.find_element(By.CSS_SELECTOR, ".card-header a.btn-primary")
    assert "Add Student" in btn.text
    assert btn.get_attribute("href").endswith("/add")


def test_clicking_add_button_navigates_to_add_page(driver, app_url):
    driver.get(app_url)
    driver.find_element(By.CSS_SELECTOR, ".card-header a.btn-primary").click()
    assert driver.current_url.rstrip("/").endswith("/add")
