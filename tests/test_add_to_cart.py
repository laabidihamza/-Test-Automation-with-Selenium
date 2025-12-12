# tests/test_add_to_cart.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_add_product_to_cart(driver):
    driver.get("https://automationexercise.com/products")

    # Search for "Blue Top"
    search_input = driver.find_element(By.ID, "search_product")
    search_input.send_keys("Blue Top")
    driver.find_element(By.ID, "submit_search").click()

    # Click 'Add to cart' on first result
    add_cart_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Add to cart')]"))
    )
    add_cart_btn.click()

    # Wait for modal and click 'Continue Shopping'
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CLASS_NAME, "btn-success"))
    ).click()

    # Go to Cart
    driver.find_element(By.LINK_TEXT, "Cart").click()

    # Verify "Blue Top" is in cart
    cart_items = driver.find_elements(By.XPATH, "//td[@class='cart_description']/h4/a")
    product_names = [item.text for item in cart_items]
    assert "Blue Top" in product_names