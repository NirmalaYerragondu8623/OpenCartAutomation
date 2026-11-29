from playwright.sync_api import Page
from pages.base_page import BasePage

class NewsletterPage(BasePage):
    def __init__(self,page:Page):
        self.page=page

        super().__init__(page)

        # Locating Elements
        self.page_heading=page.get_by_role("heading",name="Newsletter Subscription")
        self.subscription_btn=page.locator("#input-newsletter")

    # def is_check_subscription_button(self):
    #     return self.subscription_btn.is_checked()
