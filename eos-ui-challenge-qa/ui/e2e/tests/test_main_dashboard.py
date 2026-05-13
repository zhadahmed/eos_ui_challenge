import json

import pytest
from playwright.sync_api import Page, expect
from ui.e2e.pages.dashboardPage import DashboardPage


class TestMainDashboard:

    @pytest.fixture(autouse=True)
    def setup(self, page:Page):
        self.dashboard_page = DashboardPage(page)
        self.dashboard_page.navigate()

    def test_dashboard(self, page):
        dashboard_page = DashboardPage(page)
        dashboard_page.navigate()

    def test_load_all(self,page):
        expect(self.dashboard_page.job_rows.first).to_be_visible()
        #assert row populates
        assert self.dashboard_page.get_row_count() > 0

    # one of the scenarios caught in bug report
    def test_page_reload(self, page):
        expect(self.dashboard_page.job_rows.first).to_be_visible()
        count = self.dashboard_page.get_row_count()
        self.dashboard_page.page.reload()
        # testing if rows reload
        expect(self.dashboard_page.job_rows.first).to_be_visible()
        updated_count = self.dashboard_page.get_row_count()
        assert count == updated_count, f"Rows Missing"

    # using data extracting to the json

    def test_verify_all_regions_from_json(self,page):
        #load data
        with open('ui/e2e/tests/data/regions_ui.json') as f:
            all_data =json.load(f)
        
        # using each region name
        for region_name, jobs in all_data.items():
            self.dashboard_page.select_region(region_name)
            rows = self.dashboard_page.job_rows
            #assert
            expect(rows).to_have_count(len(jobs))
            # check rows
        for i, job in enumerate(jobs):
            row= rows.nth(i)
            cell = row.locator("td")

            expect(cell.nth(0)).to_have_text(job['job_name'])
            expect(cell.nth(1)).to_have_text(job['status'])
            expect(cell.nth(2)).to_have_text(job['region'])
            expect(cell.nth(3)).to_have_text(job['days'])
            expect(cell.nth(4)).to_have_text(job['complete'])





