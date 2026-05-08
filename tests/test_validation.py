from selenium.webdriver.common.by import By


def test_required_validation_blocks_empty_submit(driver, app_url):
    driver.get(f"{app_url}/add")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    # Browser-level HTML5 validation keeps us on the same /add page
    assert "/add" in driver.current_url
    name_input = driver.find_element(By.ID, "name")
    is_invalid = driver.execute_script(
        "return arguments[0].matches(':invalid');", name_input
    )
    assert is_invalid is True


def test_marks_input_rejects_value_above_100(driver, app_url, unique_roll):
    driver.get(f"{app_url}/add")
    driver.find_element(By.ID, "name").send_keys("Over Marks")
    driver.find_element(By.ID, "rollNumber").send_keys(unique_roll)
    driver.find_element(By.ID, "course").send_keys("DevOps")
    marks_input = driver.find_element(By.ID, "marks")
    marks_input.send_keys("150")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    # HTML5 max constraint should keep us on /add
    assert "/add" in driver.current_url
    is_invalid = driver.execute_script(
        "return arguments[0].matches(':invalid');", marks_input
    )
    assert is_invalid is True


def test_marks_input_rejects_negative_value(driver, app_url, unique_roll):
    driver.get(f"{app_url}/add")
    driver.find_element(By.ID, "name").send_keys("Negative Marks")
    driver.find_element(By.ID, "rollNumber").send_keys(unique_roll)
    driver.find_element(By.ID, "course").send_keys("DevOps")
    marks_input = driver.find_element(By.ID, "marks")
    marks_input.send_keys("-5")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    assert "/add" in driver.current_url
    is_invalid = driver.execute_script(
        "return arguments[0].matches(':invalid');", marks_input
    )
    assert is_invalid is True
