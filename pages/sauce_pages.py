from playwright.sync_api import Page

class SaucePages:
    def __init__(self, page: Page):
        self.page = page
        # Login Locators
        self.user_input = page.locator("[data-test='username']")
        self.pass_input = page.locator("[data-test='password']")
        self.login_btn = page.locator("[data-test='login-button']")
        
        # Inventory/Cart Locators
        self.backpack_add_btn = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.cart_icon = page.locator(".shopping_cart_link")
        
        # Checkout Locators
        self.checkout_btn = page.locator("[data-test='checkout']")
        self.first_name = page.locator("[data-test='firstName']")
        self.last_name = page.locator("[data-test='lastName']")
        self.zip_code = page.locator("[data-test='postalCode']")
        self.continue_btn = page.locator("[data-test='continue']")
        self.finish_btn = page.locator("[data-test='finish']")
        self.success_msg = page.locator(".complete-header")

        # Error message locator for negative cases
        self.error_message = page.locator("[data-test='error']")

    def login(self, user, pwd):
        self.page.goto("https://www.saucedemo.com/")
        self.user_input.fill(user)
        self.pass_input.fill(pwd)
        self.login_btn.click()