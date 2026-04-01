from time import sleep
import pytest
from pages.base_page import BasePage
from pages.home_page import HomePage
from pages.quality_assurance_page import QualityAssurancePage
from pages.job_page import JobPage
from constants.home_page_locator import *
from constants.careers_page_locator import *
from constants.quality_assurance_page_locator import *


@pytest.mark.usefixtures("setup")
class TestInsider:

    def test_insider(self):
        base = BasePage(self.driver)
        home = HomePage(self.driver)
        quality_assurance = QualityAssurancePage(self.driver)
        job = JobPage(self.driver)


        # Çerezler kabul edilir.
        home.click_accept_all_button()

        # Ana sayfanın açıldığı doğrulanır.
        assert self.driver.current_url == "https://insiderone.com/", f"Expected 'https://insiderone.com/', but found '{self.driver.current_url}'"
        base.screenshot("screenshot/home_page.png")
    
        #Sayfanın altına scroll yapılır ve "we are hiring" butonun görüntülendiği doğrulanır.
        assert (we_are_hiring_button := base.wait_for_element_to_be_visible(WE_ARE_HIRING_BUTTON)).text == "We're hiring", f"Expected: 'We're hiring', but found: '{we_are_hiring_button.text}'"
        home.scroll_we_are_hiring_button()

        # ""we are hiring" butonuna tıklanır.
        home.click_we_are_hiring_button()

        # "Careers" sayfasının açıldığı doğrulanır.
        assert self.driver.current_url == "https://insiderone.com/careers/", f"Expected 'https://insiderone.com/careers/', but found '{self.driver.current_url}'"
        base.screenshot("screenshot/careers_page.png")

        #OPEN ROLES BUTTON BULUNDUĞU DOĞRULANIR
        assert (explore_open_roles_button := base.wait_for_element_to_be_visible(EXPLORE_OPEN_ROLES_BUTTON)).text == "Explore open roles", f"Expected: 'Explore open roles', but found: '{explore_open_roles_button.text}'"
        home.click_explore_open_role_button()
#############################
        #X OPEN POSITIONS butonuna tıklanır.
        home.click_x_open_positions_button()
#############################

        sleep(5)
        
        # Lokasyonda "Istanbul, Turkey" seçeneğine tıklanır ve "Istanbul, Turkey" seçeneğinin görüntülendiği doğrulanır.
        quality_assurance.click_filter_by_location()
        quality_assurance.select_city("Istanbul, Turkiye")        
        quality_assurance.click_filter_by_team()
        quality_assurance.select_team("Quality Assurance")        
        assert (joblist :=base.wait_for_element_to_be_visible(JOBLIST)).text == "QUALITY ASSURANCE", f"QUALITY ASSURANCE', but found: {joblist}"
        sleep(2)


        # Lokasyon ve Departman isimleri doğrulanır.
        assert "Software Quality Assurance Engineer (Remote)" in (title := base.wait_for_element_to_be_visible(TITLE_JOB)).text, f"Expected 'Software Quality Assurance Engineer (Remote)' to be in '{title.text}'"
        assert "ISTANBUL, TURKIYE" in (location := base.wait_for_element_to_be_visible(LOCATION)).text, f"ISTANBUL, TURKIYE' to be in '{location.text}'"
        base.screenshot("screenshot/job_page.png")

        # "Apply Button"butona tıklanır.
        job.click_to_apply_button()
        
        # Başvuru sayfasının açıldığı doğrulanır.
        assert "jobs.lever.co/insiderone" in self.driver.current_url, f"Expected 'jobs.lever.co/insiderone' to be in '{self.driver.current_url}'"
        base.screenshot("screenshot/aplication_page.png")