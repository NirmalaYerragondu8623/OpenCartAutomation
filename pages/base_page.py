from playwright.sync_api import Page, Locator

class BasePage:
    def __init__(self,page:Page):
        self.page=page

    def click(self,locator:Locator):
        locator.click()

    def enter_text(self,locator:Locator,text:str):
        locator.fill(text)

    def get_text(self,locator:Locator):
        return locator.inner_text()

    def is_visible(self,locator:Locator):
        return locator.is_visible()

    def navigate_to(self,url:str):
        self.page.goto(url)

    def get_page_title(self):
        return self.page.title()

    def check_box(self,locator:Locator):
        locator.check()

    def get_attribute(self,locator:Locator,attribute:str):
        return locator.get_attribute(attribute)