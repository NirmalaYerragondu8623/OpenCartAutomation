from playwright.sync_api import Page
from pages.base_page import BasePage

class MyAccountPage(BasePage):
    def __init__(self,page:Page):
        self.page=page

        super().__init__(page)

        # Locating Elements
        self.newsletter=page.get_by_role("link",name="Subscribe / unsubscribe to newsletter")

    def click_subscription(self):
        self.click(self.newsletter)

    def get_page_title(self):
        return self.page.title()

    
    
