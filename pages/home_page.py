from time import sleep
import pytest
from pages.base_page import *
from constants.home_page_locator import *

@pytest.mark.usefixtures("setup")
class HomePage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    def click_accept_all_button(self):
        self.click_to_element(CLICK_ACCEPT_ALL_BUTTON)

    def scroll_we_are_hiring_button(self):
        self.scroll_to_element(WE_ARE_HIRING_BUTTON)
        sleep(2)
        
    def click_we_are_hiring_button(self):
        self.click_to_element(WE_ARE_HIRING_BUTTON)
    
    def verify_explore_open_roles_button(self):
        try:
            button = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(EXPLORE_OPEN_ROLES_BUTTON)
            )
            assert button.is_displayed(), "Buton sayfada görünür değil!"
            print("Buton sayfada mevcut ve görünür.")
            return True
        except:
            print("Buton sayfada bulunamadı!")
            return False
        
    def click_explore_open_role_button(self):
        self.click_to_element(EXPLORE_OPEN_ROLES_BUTTON)
        sleep(2)

    def click_x_open_positions_button(self):
        sleep(2)
        self.click_to_element(X_OPEN_POSITIONS_BUTTON)

    
