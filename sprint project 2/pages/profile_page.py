from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.action_chains import ActionChains


class ProfilePage:

    def __init__(self, driver):
        self.driver = driver

        self.wait = WebDriverWait(driver, 60)

    def open_basic_profile(self):
        # Click profile icon

        profile_icon = self.wait.until(

            EC.element_to_be_clickable((By.CSS_SELECTOR, "img[alt*='profile']"))

        )

        ActionChains(self.driver).move_to_element(profile_icon).click().perform()

        # Click Profile

        profile_btn = self.wait.until(

            EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Profile']"))

        )

        profile_btn.click()

        # Click Basic Profile

        basic_profile_btn = self.wait.until(

            EC.element_to_be_clickable((By.XPATH, "//*[normalize-space()='Basic Profile']"))

        )

        basic_profile_btn.click()

    def update_profile(self, name, email):
        name_input = self.wait.until(

            EC.visibility_of_element_located((By.NAME, "nameText"))

        )

        name_input.clear()

        name_input.send_keys(name)

        email_input = self.wait.until(

            EC.visibility_of_element_located((By.NAME, "emailText"))

        )

        email_input.clear()

        email_input.send_keys(email)
