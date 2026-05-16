from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


def test_flight_booking(driver):
    wait = WebDriverWait(driver, 40)

    # 1. Open Expedia
    driver.get("https://www.expedia.com/")

    # 2. Wait for page load
    wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    # 3. Close popup (if any)
    try:
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(@aria-label,'Dismiss')]"))).click()
    except:
        pass

    # 4. Click Flights tab (FIXED - YOUR ISSUE)
    flights_tab = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//a[.//span[text()='Flights']]")
    ))
    flights_tab.click()

    # 5. Origin
    origin = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(@aria-label,'Leaving')]")))
    origin.click()

    origin_input = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//input[contains(@placeholder,'Where are you leaving')]")))
    origin_input.send_keys("New York")
    origin_input.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

    # 6. Destination (from your inspect)
    dest = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[@aria-label='Where to?']")))
    dest.click()

    dest_input = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//input[contains(@placeholder,'Where are you going')]")))
    dest_input.send_keys("London")
    dest_input.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

    # 7. Date selector
    date_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[@data-testid='uitk-date-selector-input1-default']")))
    date_btn.click()

    # select dates
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "(//button[@data-day])[10]"))).click()

    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "(//button[@data-day])[15]"))).click()

    try:
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(),'Done')]"))).click()
    except:
        pass

    # 8. Search button
    search = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[@id='search_button']")))
    search.click()

    # 9. Wait results
    wait.until(EC.presence_of_element_located(
        (By.XPATH, "//ul[contains(@data-testid,'listings')]")))

    # 10. Select first flight
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "(//button[contains(text(),'Select')])[1]"))).click()

    # 11. Continue if available
    try:
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(.,'Continue')]"))).click()
    except:
        pass

    # 12. Continue as guest (optional)
    try:
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(.,'Continue as guest')]"))).click()
    except:
        pass

    # 13. Final check
    final_page = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@name='firstName']")))

    assert final_page.is_displayed()