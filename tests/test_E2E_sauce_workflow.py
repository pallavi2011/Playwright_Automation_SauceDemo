from playwright.sync_api import expect
from pages.sauce_pages import SaucePages

def test_full_purchase_flow(page):
    sauce = SaucePages(page)

    #Login
    sauce.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    # Add Product to Cart
    sauce.backpack_add_btn.click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
    sauce.cart_icon.click()
    expect(page.locator(".inventory_item_name")).to_have_text("Sauce Labs Backpack")

    # Complete Checkout
    sauce.checkout_btn.click()
    sauce.first_name.fill("Test")
    sauce.last_name.fill("User")
    sauce.zip_code.fill("12345")
    sauce.continue_btn.click()
    
    # Overview page validation
    expect(page.locator(".summary_total_label")).to_contain_text("$32.39")
    
    sauce.finish_btn.click()
    expect(sauce.success_msg).to_have_text("Thank you for your order!")

    # 1. NEGATIVE TEST: Locked Out User
def test_login_locked_out_user(page):
    sauce = SaucePages(page)
    sauce.login("locked_out_user", "secret_sauce")
    
    # Validation: Error message should appear
    expect(sauce.error_message).to_be_visible()
    expect(sauce.error_message).to_contain_text("Sorry, this user has been locked out")

# 2. NEGATIVE TEST: Invalid Password
def test_login_invalid_credentials(page):
    sauce = SaucePages(page)
    sauce.login("standard_user", "wrong_password")
    
    # Validation: Specific error for mismatch
    expect(sauce.error_message).to_be_visible()
    expect(sauce.error_message).to_contain_text("Username and password do not match")

# 3. NEGATIVE TEST: Missing Information at Checkout
def test_checkout_missing_info(page):
    sauce = SaucePages(page)
    sauce.login("standard_user", "secret_sauce")
    
    # Navigate to checkout
    sauce.backpack_add_btn.click()
    sauce.cart_icon.click()
    sauce.checkout_btn.click()
    
    # Attempt to continue without filling First Name or Zip
    sauce.continue_btn.click()
    
    # Form should stay on same page and show error
    expect(sauce.error_message).to_be_visible()
    expect(sauce.error_message).to_contain_text("First Name is required")