# tests/test_search.py
import pytest
from selenium.webdriver.common.by import By

def test_product_search(driver):
    driver.get("https://automationexercise.com/products")

    # Perform search
    search_input = driver.find_element(By.ID, "search_product")
    search_input.send_keys("Men Tshirt")
    driver.find_element(By.ID, "submit_search").click()

    # Verify results page
    assert "searched products" in driver.find_element(By.CLASS_NAME, "title").text.lower()

    # Check that results contain products
    product_names = driver.find_elements(By.XPATH, "//div[@class='productinfo text-center']/p")
    assert len(product_names) > 0
    assert any("men" in name.text.lower() and "tshirt" in name.text.lower() for name in product_names)