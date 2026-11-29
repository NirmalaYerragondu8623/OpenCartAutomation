from playwright.sync_api import Page
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self,page:Page):
        self.page=page

        super().__init__(page)

        # Locating Elements
        self.page_heading=page.get_by_role("heading",name="Returning Customer")
        self.alt_heading=page.get_by_role("heading",name="New Customer")
        self.register_continue_btn=page.get_by_role("link",name="Continue")
        self.right_register_link=page.locator(".list-group-item").nth(1)

    def click_register_continue_btn(self):
        self.click(self.register_continue_btn)

    def click_right_register_link(self):
        self.click(self.right_register_link)
