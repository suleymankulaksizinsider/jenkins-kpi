from selenium.webdriver.common.by import By

BASE_URL = "https://insiderone.com/"

CLICK_ACCEPT_ALL_BUTTON = (By.CSS_SELECTOR,"#wt-cli-accept-all-btn")
CLICK_CAREERS_BUTTON = (By.CSS_SELECTOR,".new-menu-dropdown-layout-6-mid-container a:nth-of-type(2)")
WE_ARE_HIRING_BUTTON = (By.XPATH,"//a[@href='/careers/']")
EXPLORE_OPEN_ROLES_BUTTON = (By.CSS_SELECTOR,"#page-wrapper > div > div.elementor-element.elementor-element-22cdff4.e-con-full.e-flex.e-con.e-parent.e-lazyloaded > div > div > div > div > div.insiderone-hero-banner-content-left > div.insiderone-hero-banner-content-left-content > div.insiderone-hero-banner-content-buttons > a")
X_OPEN_POSITIONS_BUTTON = (By.CSS_SELECTOR,"#open-roles > div > div > div > div.insiderone-icon-cards-grid.columns-3 > div.insiderone-icon-cards-grid-item.elementor-repeater-item-eebcfcb > div > a")
LOCATION_DROPDOWN_BUTTON = (By.CSS_SELECTOR,"body > div.content-wrapper.list-page > div > div > div > div.filter-bar > div:nth-child(2) > div.filter-button.has-selected-filter.filter-button-mlp")
LOCATION_DROPDOWN_OPTIONS_BUTTON = (By.CSS_SELECTOR,"body > div.content-wrapper.list-page > div > div > div > div.filter-bar > div:nth-child(2) > div.filter-button.has-selected-filter.filter-button-mlp")
