import pytest
from pages.base_page import *
from pages.quality_assurance_page import *

@pytest.mark.usefixtures("setup")
class JobPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    def get_new_window(self):
        self.switch_to_new_window(1)

    def click_to_apply_button(self):
        self.click_to_element(APPLY_BUTTON)
        sleep(3)