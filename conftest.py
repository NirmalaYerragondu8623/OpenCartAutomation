import pytest
from utilities.config import BASE_URL
import allure
from allure_commons.types import AttachmentType

@pytest.fixture
def open_cart_page(page):
    page.goto(BASE_URL)
    return page

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome=yield
    report=outcome.get_result()

    if report.when=="call" and report.failed:
        page=item.funcargs.get("page")
        if page:
            screenshot=page.screenshot()

            allure.attach(
                screenshot,
                name=f"{item.name}-failure",
                attachment_type=AttachmentType.PNG
            )