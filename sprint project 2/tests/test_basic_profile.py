from pages.login_page import LoginPage
from pages.profile_page import ProfilePage

def test_basic_profile_update(driver):
   login = LoginPage(driver)
   profile = ProfilePage(driver)
   # Open site & login
   login.open_site()
   login.login_with_mobile("8463929394")  # YOUR NUMBER
   # ⏳ MANUALLY ENTER OTP in browser
   # WAIT until homepage loads after OTP
   profile.open_basic_profile()
   profile.update_profile(
       name="Sanjana Gundimeda",
       email="sanjanagundimeda123@gmail.com"
   )