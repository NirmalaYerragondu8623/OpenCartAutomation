from playwright.sync_api import Page
from pages.base_page import BasePage

class HomePage(BasePage):
    def __init__(self,page:Page):
        self.page=page

        super().__init__(page)

        # Element Locators
        self.my_account_btn=page.get_by_role("button",name="My Account")
        self.register_btn=page.get_by_role("link",name="Register")
        self.login_btn=page.get_by_role("link",name="Login")
        self.logo=page.locator("#logo")

    def select_register(self):
        self.click(self.my_account_btn)
        self.click(self.register_btn)

    def select_login(self):
        self.click(self.my_account_btn)
        self.click(self.login_btn)