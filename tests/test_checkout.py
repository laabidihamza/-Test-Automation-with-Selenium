# tests/test_checkout.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_checkout_process(driver):
    # --- Step 1: Login with existing credentials ---
    driver.get("https://automationexercise.com/login")

    # Replace these with your actual credentials
    EMAIL = "abidi.hamza000@gmail.com"  # <-- UPDATE THIS
    PASSWORD = "vsDhVLC5GJmphU@"  # <-- UPDATE THIS

    driver.find_element(By.NAME, "email").send_keys(EMAIL)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()

    # # Verify login was successful
    # WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located((By.LINK_TEXT, "Logout"))
    # )
    # assert "Logged in as Hamza" in driver.page_source  # Adjust if your username is different

    # --- Step 2: Go to Cart ---
    driver.find_element(By.LINK_TEXT, "Cart").click()

    # --- Step 3: Proceed to Checkout ---
    driver.find_element(By.XPATH, "//a[@class='btn btn-default check_out']").click()

    # --- Step 4: Place Order (This will take us to the Payment page) ---
    # The 'Place Order' button is an <a> tag, not a <button>
    # Wait for the 'Place Order' link to be clickable
    place_order_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Place Order']"))
    )
    place_order_link.click()

    # --- Step 5: Fill Payment Information ---
    # Wait for the payment form to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "name_on_card"))
    )

    # Fill in the payment details
    driver.find_element(By.NAME, "name_on_card").send_keys("Hamza Laabidi")  # <-- Update as needed
    driver.find_element(By.NAME, "card_number").send_keys("4242424242424242")  # Test card
    driver.find_element(By.NAME, "cvc").send_keys("123")
    driver.find_element(By.NAME, "expiry_month").send_keys("12")
    driver.find_element(By.NAME, "expiry_year").send_keys("2027")

    # --- Step 6: Pay and Confirm Order ---
    driver.find_element(By.ID, "submit").click()  # This is the "Pay and Confirm Order" button

    # --- Step 7: Verify Order Placed Success ---
    # Wait for the success message
    success_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "title"))
    )
    # assert "Order Placed!" in success_message.text
    assert "ORDER PLACED!" in success_message.text