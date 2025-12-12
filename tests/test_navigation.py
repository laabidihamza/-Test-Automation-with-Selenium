import pytest

from selenium.webdriver.common.by import By

def test_navigation(driver):
    # Go to products page (remove extra spaces in URL!)
    driver.get("https://automationexercise.com/products")

    # Verify page loaded
    assert "All Products" in driver.title

    # Navigate to Home
    driver.find_element(By.LINK_TEXT, "Home").click()
    assert "Automation Exercise" in driver.title
    assert driver.current_url == "https://automationexercise.com/"

    # Navigate back to Products — use PARTIAL_LINK_TEXT to avoid whitespace/icon issues
    driver.find_element(By.PARTIAL_LINK_TEXT, "Products").click()

    # Final check
    assert "All Products" in driver.title
    assert driver.current_url == "https://automationexercise.com/products"