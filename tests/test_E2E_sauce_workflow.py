from playwright.sync_api import expect
from pages.sauce_pages import SaucePages

def test_full_purchase_flow(page):
    swag = SaucePages(page)

    #Login
    swag.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    # Add Product to Cart
    swag.backpack_add_btn.click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
    swag.cart_icon.click()
    expect(page.locator(".inventory_item_name")).to_have_text("Sauce Labs Backpack")

    # Complete Checkout
    swag.checkout_btn.click()
    swag.first_name.fill("Test")
    swag.last_name.fill("User")
    swag.zip_code.fill("12345")
    swag.continue_btn.click()
    
    # Overview page validation
    expect(page.locator(".summary_total_label")).to_contain_text("$32.39")
    
    swag.finish_btn.click()
    expect(swag.success_msg).to_have_text("Thank you for your order!")