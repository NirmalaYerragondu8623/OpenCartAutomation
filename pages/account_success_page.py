from playwright.sync_api import Page
from pages.base_page import BasePage

class AccountSuccessPage(BasePage):
    def __init__(self,page:Page):
        self.page=page
        super().__init__(page)

        # Locators elements
        self.page_heading=page.get_by_role("heading",name="Your Account Has Been Created!")
        self.continue_button=page.get_by_role("link",name="Continue")

    # Action methods
    def click_continue(self):
        self.click(self.continue_button)

    def get_page_heading(self):
        return self.get_text(self.page_heading)
