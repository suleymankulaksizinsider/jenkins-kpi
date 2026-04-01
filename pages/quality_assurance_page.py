from time import sleep
import pytest
from pages.base_page import *
from constants.quality_assurance_page_locator import *

@pytest.mark.usefixtures("setup")
class QualityAssurancePage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    def new_url(self, url):
        self.navigate_to_url(url)

    def click_see_all_qa_jobs(self):
        self.click_to_element(SEE_ALL_QA_JOBS)

    def wait_quality_asusurance(self):
        self.wait_for_element_presence(WAIT_QUALITY_ASSURANCE)

    def click_filter_by_location(self):
        sleep(1.3)
        self.click_to_element(CLICK_FILTER_BY_LOCATION)

    def click_filter_by_team(self):
        self.click_to_element(CLICK_FILTER_BY_TEAM)

    def click_istanbul_turkey(self):
        self.click_to_element(CLICK_ISTANBUL_TURKEY)

    def click_view_role_button(self):
        self.get_element_index(0,VIEW_ROLE_BUTTON)
        self.hover_over_element_click(VIEW_ROLE_BUTTON)

    def hover_job(self):
        self.hover_over_element(LOCATION)
        time.sleep(2)

    def select_city(self, city_name):

        team_locator = (
            By.XPATH,
            f"//a[@class='category-link' and normalize-space()='{city_name}']"
        )

        city = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(team_locator)
        )

        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", city)
        city.click()

    def select_team(self, team_name):

        team_locator = (
            By.XPATH,
            f"//a[@class='category-link' and normalize-space()='{team_name}']"
        )

        team = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(team_locator)
        )

        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", team)
        team.click()