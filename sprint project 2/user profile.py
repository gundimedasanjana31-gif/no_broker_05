import time

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common import actions
from selenium.webdriver.common.by import By
from selenium.webdriver.remote import webelement
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait

# from selenium.webdriver.support.wait import WebDriverWait

# from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
# driver.get("https://www.nobroker.in/")
driver.maximize_window()

# signup_link=driver.find_element(By.LINK_TEXT,value="Sign up")
# signup_link.click()
try:
    driver.get("https://www.nobroker.in/")
    time.sleep(2)
    # ----Click signup.login
    login_button = driver.find_element(By.XPATH, '//*[@id="navHeader"]/div[5]/div[2]/div[1]/div')
    login_button.click()
    time.sleep(3)
    # ---Enter mobile number
    mobile_input = driver.find_element(By.XPATH, '//*[@id="signUp-phoneNumber"]')
    mobile_input.send_keys("8463929394")
    time.sleep(30)
    # ----wait to enter otp manually

    # input()
    # ----verify login
    verify_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'signUpSubmit')))
    verify_button.click()
    time.sleep(20)
    profile_trigger = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,
                                                                   "img[alt*='profile'], div[data-testid='user-profile'], div[class*='userMenu'], span[class*='profile'], button[aria-label*='Profile']")))
    actions.move_to_element(profile_trigger).pause(0.5).perform()
    dropdown_container = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "div[role='menu'], ul[role='menu'], div[class*='dropdown'], div[class*='menu']")))
    target_item_text = "Profile"  # <-- change to the desired option
    dropdown_item = wait.until(EC.element_to_be_clickable(
        (By.XPATH, f".//div[role='menu']//a[normalize-space()='{target_item_text}'] | "
                   f".//ul[role='menu']//li[.//text()[normalize-space()='{target_item_text}']] | "
                   f".//*[contains(@class,'menu')]//*[normalize-space()='{target_item_text}']")
    ))

    # Move & click via ActionChains (works better for hover-driven menus)
    actions.move_to_element(dropdown_item).pause(0.2).click().perform()
    wait.until(EC.any_of(
        EC.url_contains("profile"),
        EC.presence_of_element_located((By.XPATH, "//*[contains(., 'Profile') and self::h1 or self::h2]"))
    ))
except Exception as e:
    print("Error occured: ", e)
# finally:
#     time.sleep(20)
#     driver.quit()
# ===================== WAIT FOR LOGIN TO COMPLETE =====================
profile_input = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//*[@id='profile-icon']/div/div[1]/img")))
profile_input.click()
profile_option = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Profile']"))
)
profile_option.click()
time.sleep(2)
basic_profile = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//div[normalize-space()='Basic Profile']"))
)
basic_profile.click()
# ===== Navigate Profile Sections =====
your_shortlists = WebDriverWait(driver, 10).until(
   EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'Your Shortlists')]"))
)
your_shortlists.click()
time.sleep(2)
owners_contacted = WebDriverWait(driver, 10).until(
   EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'Owners you Contacted')]"))
)
owners_contacted.click()
time.sleep(2)
your_payments = WebDriverWait(driver, 10).until(
   EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'Your Payments')]"))
)
your_payments.click()
time.sleep(2)
your_properties = WebDriverWait(driver, 10).until(
   EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'Your Properties')]"))
)
your_properties.click()
time.sleep(2)
interested_properties = WebDriverWait(driver, 10).until(
   EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'Interested in your Properties')]"))
)
interested_properties.click()
# time.sleep(5)
# dropdown_button=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.ID, 'transform -rotate-90')))
# dropdown_button.click()
# wait = WebDriverWait(driver, 10)
# user_profile_input = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'profile-menu-dropdown')))
# user_profile_input.click()
time.sleep(10)
actions = ActionChains(driver)
# Basic_profile_input = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'nb__o507g nb__2dNt_')))
# Basic_profile_input.click()
profile_input = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'profile-menu-dropdown')))
profile_input.click()
name = driver.find_element(by=By.NAME, value="nameText")

email_address = driver.find_element(by=By.NAME, value="emailText")

