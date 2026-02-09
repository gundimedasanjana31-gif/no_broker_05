from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

        self.wait = WebDriverWait(driver, 60)

    def open_site(self):
        self.driver.get("https://www.nobroker.in/")

    def login_with_mobile(self, mobile_number):
        login_btn = self.wait.until(

            EC.element_to_be_clickable((By.XPATH, "//div[text()='Login']"))

        )

        login_btn.click()

        mobile_input = self.wait.until(

            EC.visibility_of_element_located((By.ID, "signUp-phoneNumber"))

        )

        mobile_input.send_keys(mobile_number)

        continue_btn = self.wait.until(

            EC.element_to_be_clickable((By.XPATH, "//button[text()='Continue']"))

        )

        continue_btn.click()

        print("⏳ ENTER OTP MANUALLY, then wait 20 seconds...")



