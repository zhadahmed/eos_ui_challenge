from playwright.sync_api import Page, Locator

class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "http://localhost:4200"

        #locators
        self.region_dropdown= page.locator("select#region-filter")
        self.job_rows = page.locator("table tbody tr")
        self.region_cells = page.locator("table tbody tr td:nth-child(3)")

    def navigate(self):
        self.page.goto(self.url)

    def filter_by_region(self, region_name: str):
        self.page.goto(self.url)
    
    def get_row_count(self) -> int:
        return self.job_rows.count()
    
    def get_status(self, status_text: str) ->Locator:
        return self.page.locator(".badge", has_text = status_text).first
    
    def get_element_background_color(self, locator: Locator) -> str:
        return locator.evaluate("el => window.getComputedStyle(el).backgroundColor")
    
    def select_region(self, region_text):
        self.region_dropdown.select_option(label=region_text)