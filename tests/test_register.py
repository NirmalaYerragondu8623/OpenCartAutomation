from pages.register_page import RegisterPage
from utilities.config import REGISTER_URL
from test_data.registration_data import generate_registration_data, EXISTING_EMAIL_DATA,INVALID_EMAIL_DATA, PASSWORD_COMPLEXITY_DATA
from playwright.sync_api import expect
from pages.account_success_page import AccountSuccessPage
from pages.my_account_page import MyAccountPage
from pages.newsletter_page import NewsletterPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
import pytest
import re
from utilities.database import Database

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_registration_page_loads(open_cart_page):
    page=open_cart_page

    #navigate to the registration page
    page.goto(REGISTER_URL)

    # Create object for RegisterPage
    register=RegisterPage(page)

    # Verify registration page heading
    #print(register.get_page_heading())
    assert register.get_page_heading()=="Register Account"

@pytest.mark.smoke
def test_register_with_mandatory_fields(open_cart_page):
    page=open_cart_page
    page.goto(REGISTER_URL)

    register = RegisterPage(page)
    accSuccess=AccountSuccessPage(page)

    reg_data=generate_registration_data()
    register.enter_first_name(reg_data["first_name"])
    register.enter_last_name(reg_data["last_name"])
    register.enter_email(reg_data["email"])
    register.enter_password(reg_data["password"])

    expect(register.newsletter_subscription).not_to_be_checked()

    register.accept_privacy_policy()
    register.click_continue()

    expect(accSuccess.page_heading).to_be_visible()


def test_register_without_entering_data(open_cart_page):
    page = open_cart_page
    page.goto(REGISTER_URL)

    register = RegisterPage(page)

    # Verify that Continue is enabled before clicking
    print("Continue enabled:",
          register.continue_button.is_enabled())

    register.click_continue()

    # First Name Validation
    expect(page.locator("#error-firstname")).to_contain_text("First Name must be between 1 and 32 characters!")

    #Last Name Validation
    expect(page.locator("#error-lastname")).to_contain_text("Last Name must be between 1 and 32 characters!")

    #Email Validation
    expect(page.locator("#error-email")).to_contain_text("E-Mail Address does not appear to be valid!")

    #Password Validation
    expect(page.locator("#error-password")).to_contain_text("Password must be between 6 and 40 characters!")

    # Privacy Policy validation
    expect(page.locator(".alert")).to_contain_text(
        "You must agree to the Privacy Policy!"
    )

def test_register_with_all_fields(open_cart_page):
    page=open_cart_page
    page.goto(REGISTER_URL)

    register = RegisterPage(page)
    accSuccess=AccountSuccessPage(page)

    reg_data=generate_registration_data()

    register.enter_first_name(reg_data["first_name"])
    register.enter_last_name(reg_data["last_name"])
    register.enter_email(reg_data["email"])
    register.enter_password(reg_data["password"])

    register.select_newsletter_subscription()

    register.accept_privacy_policy()

    expect(register.first_name).to_have_value(reg_data["first_name"])
    expect(register.last_name).to_have_value(reg_data["last_name"])
    expect(register.email).to_have_value(reg_data["email"])
    expect(register.password).to_have_value(reg_data["password"])
    expect(register.newsletter_subscription).to_be_checked()
    expect(register.privacy_policy_toggle).to_be_checked()
      
    register.click_continue()

    expect(accSuccess.page_heading).to_be_visible()

def test_register_with_No_subscription(open_cart_page):
    # This checks whether the Subscription is Showing NO when we don't check it.
    page=open_cart_page
    page.goto(REGISTER_URL)
    
    register = RegisterPage(page)
    accSuccess=AccountSuccessPage(page)
    myAccount=MyAccountPage(page)
    newsLetter=NewsletterPage(page)
    
    reg_data=generate_registration_data()
    
    register.enter_first_name(reg_data["first_name"])
    register.enter_last_name(reg_data["last_name"])
    register.enter_email(reg_data["email"])
    register.enter_password(reg_data["password"])

    expect(register.first_name).to_have_value(reg_data["first_name"])
    expect(register.last_name).to_have_value(reg_data["last_name"])
    expect(register.email).to_have_value(reg_data["email"])
    expect(register.password).to_have_value(reg_data["password"])
    expect(register.newsletter_subscription).not_to_be_checked()

    register.accept_privacy_policy()
    expect(register.privacy_policy_toggle).to_be_checked()

    register.click_continue()

    expect(accSuccess.page_heading).to_be_visible()

    expect(accSuccess.continue_button).to_be_enabled()
    accSuccess.click_continue()

    assert myAccount.get_page_title() == "My Account"
    myAccount.click_subscription()

    expect(newsLetter.page_heading).to_be_visible()
    expect(newsLetter.subscription_btn).not_to_be_checked()

def test_registration_page_navigation_methods(open_cart_page):
    page=open_cart_page

    home=HomePage(page)
    register=RegisterPage(page)
    login=LoginPage(page)

    # navigating to Register Page from Home Page
    expect(home.logo).to_be_visible()
    home.select_register()
    expect(register.page_heading).to_be_visible()


    # navigating to Register Page from Login Page
    register.select_login()
    expect(login.page_heading).to_be_visible()
    expect(login.alt_heading).to_be_visible()
    login.click_register_continue_btn()
    expect(register.page_heading).to_be_visible()

    # navigating to Register Page
    register.select_login()
    expect(login.page_heading).to_be_visible()
    expect(login.alt_heading).to_be_visible()
    login.click_right_register_link()
    expect(register.page_heading).to_be_visible()

@pytest.mark.sanity
def test_registration_with_existing_email(open_cart_page):
    page=open_cart_page
    page.goto(REGISTER_URL)

    register=RegisterPage(page)
    reg_data=EXISTING_EMAIL_DATA

    expect(register.page_heading).to_be_visible()

    register.enter_first_name(reg_data["first_name"])
    register.enter_last_name(reg_data["last_name"])
    register.enter_email(reg_data["email"])
    register.enter_password(reg_data["password"])
    register.accept_privacy_policy()

    expect(register.privacy_policy_toggle).to_be_checked()
    expect(register.continue_button).to_be_enabled()

    register.click_continue()

    expect(register.email_existing_warning).to_have_text("Warning: E-Mail Address is already registered!")  

@pytest.mark.sanity
@pytest.mark.parametrize("email",INVALID_EMAIL_DATA)
def test_register_with_invalid_email(open_cart_page,email):
    page=open_cart_page
    page.goto(REGISTER_URL)

    register=RegisterPage(page)

    reg_data=generate_registration_data()

    expect(register.page_heading).to_be_visible()

    register.enter_first_name(reg_data["first_name"])
    register.enter_last_name(reg_data["last_name"])
    register.enter_email(email)
    register.enter_password(reg_data["password"])

    register.accept_privacy_policy()
    expect(register.privacy_policy_toggle).to_be_checked()

    expect(register.continue_button).to_be_enabled()
    register.click_continue()

    is_valid = register.email.evaluate("(element) => element.checkValidity()")
    
    if is_valid is False:
        # Browser-native validation
        validation_message = register.email.evaluate("(element) => element.validationMessage")
        assert validation_message != ""
    else:
        # OpenCart application-level validation
        expect(register.email_error).to_be_visible()
        expect(register.email_error).to_contain_text("E-Mail Address does not appear to be valid!")

def test_register_using_keyboard_keys(open_cart_page):
    page=open_cart_page
    page.goto(REGISTER_URL)

    register=RegisterPage(page)
    account_success=AccountSuccessPage(page)
    reg_data=generate_registration_data()

    expect(register.page_heading).to_be_visible()
    register.first_name.focus()
    page.keyboard.type(reg_data["first_name"])
    expect(register.first_name).to_have_value(reg_data["first_name"])

    page.keyboard.press("Tab")
    page.keyboard.type(reg_data["last_name"])
    expect(register.last_name).to_have_value(reg_data["last_name"])

    page.keyboard.press("Tab")
    page.keyboard.type(reg_data["email"])
    expect(register.email).to_have_value(reg_data["email"])

    page.keyboard.press("Tab")
    page.keyboard.type(reg_data["password"])
    expect(register.password).to_have_value(reg_data["password"])

    page.keyboard.press("Tab")
    page.keyboard.press("Space")
    expect(register.newsletter_subscription).to_be_checked()

    page.keyboard.press("Tab")
    page.keyboard.press("Tab")
    page.keyboard.press("Space")
    expect(register.privacy_policy_toggle).to_be_checked()

    page.keyboard.press("Tab")
    expect(register.continue_button).to_be_focused()
    page.keyboard.press("Enter")

    expect(account_success.page_heading).to_be_visible()

def test_check_registration_placeholders(open_cart_page):
    page = open_cart_page

    # Navigate to Registration page
    home = HomePage(page)
    register=RegisterPage(page)
    home.select_register()

    expect(register.page_heading).to_be_visible()
    expect(register.first_name).to_have_attribute("placeholder","First Name")
    expect(register.last_name).to_have_attribute("placeholder","Last Name")
    expect(register.email).to_have_attribute("placeholder","E-Mail")
    expect(register.password).to_have_attribute("placeholder","Password")

'''def test_inspect_registration_field_labels(open_cart_page):
    page = open_cart_page

    home = HomePage(page)
    home.select_register()

    indicators = page.locator("form label").evaluate_all("""
    elements => elements.map(label => {
        const styles = getComputedStyle(label, "::after");

        return {
            label: label.innerText,
            after_content: styles.content,
            after_color: styles.color
        };
    })
    """)

    for indicator in indicators:
        print(indicator) '''

def test_register_with_spaces_in_mandatory_fields(open_cart_page):
    page=open_cart_page
    #page.goto(REGISTER_URL)

    home = HomePage(page)
    register=RegisterPage(page)
    home.select_register()

    expect(register.page_heading).to_be_visible()

    register.enter_first_name("   ")
    register.enter_last_name("    ")
    register.enter_email("    ")
    register.enter_password("   ")

    register.accept_privacy_policy()
    register.click_continue()

    expect(register.first_name_error).to_have_text("First Name must be between 1 and 32 characters!")
    expect(register.last_name_error).to_have_text("Last Name must be between 1 and 32 characters!")
    expect(register.email_error).to_have_text("E-Mail Address does not appear to be valid!")
    expect(register.password_error).to_have_text("Password must be between 6 and 40 characters!")


@pytest.mark.xfail(
    reason="Known defect: Password complexity validation is not implemented",
    strict=True
)
@pytest.mark.parametrize("password",PASSWORD_COMPLEXITY_DATA)
def test_password_complexity_validation(open_cart_page,password):
    page=open_cart_page
    page.goto(REGISTER_URL)

    register=RegisterPage(page)
    reg_data=generate_registration_data()

    expect(register.page_heading).to_be_visible()
    register.enter_first_name(reg_data["first_name"])
    register.enter_last_name(reg_data["last_name"])
    register.enter_email(reg_data["email"])
    register.enter_password(password)
    register.accept_privacy_policy()
    register.click_continue()

    expect(register.password_error).to_have_text("Password must meet the required complexity standards: minimum 8 characters, at least one uppercase letter, one lowercase letter, one number, and one special character.")


def test_register_with_leading_trailing_spaces(open_cart_page):
    page = open_cart_page

    home = HomePage(page)
    register = RegisterPage(page)

    reg_data = generate_registration_data()

    home.select_register()

    expect(register.page_heading).to_be_visible()

    # Enter details with leading and trailing spaces
    register.enter_first_name(f"  {reg_data['first_name']}  ")
    register.enter_last_name(f"  {reg_data['last_name']}  ")
    register.enter_email(f"  {reg_data['email']}  ")
    register.enter_password(f"  {reg_data['password']}  ")

    register.accept_privacy_policy()
    register.click_continue()

    # Verify successful registration
    expect(page).to_have_url(
        re.compile(r"route=account/success")
    )

    # Database validation
    db=Database()

    try:
        db.connect()

        query="""
        SELECT customer_id, firstname, lastname, email
        FROM oc_customer
        WHERE email=%s
        """

        customer=db.fetch_one(query,(reg_data["email"],))

        assert customer is not None, \
            "Customer was not found in the database"

        assert customer["firstname"]==reg_data["first_name"], \
            "First Name was not trimmed correctly in the database"
        assert customer["lastname"]==reg_data["last_name"],\
            "Last Name was not trimmed correctly in the database"

    finally:
        db.close()






    




