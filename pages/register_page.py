from playwright.sync_api import Page
from pages.base_page import BasePage


class RegisterPage(BasePage):
    def __init__(self,page:Page):
        super().__init__(page)

        # Locators for the registration page elements
        self.first_name=page.get_by_placeholder("First Name")
        self.last_name=page.get_by_placeholder("Last Name")
        self.email=page.get_by_placeholder("E-Mail")
        self.password=page.get_by_placeholder("Password")
        self.newsletter_subscription=page.locator("#input-newsletter")
        self.privacy_policy=page.get_by_role("link",name="Privacy Policy")
        self.privacy_policy_toggle = page.locator("input[name='agree']")
        self.continue_button=page.get_by_role("button",name="Continue")
        self.page_heading=page.get_by_role("heading",name="Register Account")
        self.login_link=page.get_by_role("link",name="login page")
        self.my_account_btn=page.get_by_role("button",name="My Account")
        self.register_btn=page.get_by_role("link",name="Register")
        self.login_btn=page.get_by_role("link",name="Login").nth(0)
        self.email_existing_warning=page.locator(".alert.alert-danger.alert-dismissible")
        self.first_name_error=page.locator("#error-firstname")
        self.last_name_error=page.locator("#error-lastname")
        self.email_error=page.locator("#error-email")
        self.password_error=page.locator("#error-password")


    # Action methods for interacting with the page elements
    def enter_first_name(self,first_name:str):
        self.enter_text(self.first_name,first_name)

    def enter_last_name(self,last_name:str):
        self.enter_text(self.last_name,last_name)

    def enter_email(self,email:str):
        self.enter_text(self.email,email)

    def enter_password(self,password:str):
        self.enter_text(self.password,password)

    def select_newsletter_subscription(self):
        self.newsletter_subscription.check()

    def accept_privacy_policy(self):
        self.check_box(self.privacy_policy_toggle)

    def click_continue(self):
        self.click(self.continue_button)

    def get_page_heading(self):
        return self.get_text(self.page_heading)

    def click_login_link(self):
        self.click(self.login_link)

    def select_register(self):
        self.click(self.my_account_btn)
        self.click(self.register_btn)

    def select_login(self):
        self.click(self.my_account_btn)
        self.click(self.login_btn)
