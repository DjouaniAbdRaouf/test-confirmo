# signup_test.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import random
import string

def random_email():
    return "test+" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + "@mail.com"

EMAIL = random_email()
PASSWORD = "Test1234!"

URL = "https://www.confirmoo.com/auth/signup"    # <-- put the real signup page
url_staging = '192.2.3.0/auth/signup'

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

try:
    driver.get(URL)
    time.sleep(2)
    # ---- Fill fields (must match HTML selectors of your site)
    driver.find_element(By.NAME, "email").send_keys(EMAIL)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.NAME, "confirmPassword").send_keys(PASSWORD)
    # Click Register button
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    print("\n--- SIGNUP TEST ---")
    print("Email:", EMAIL)
    print("Password:", PASSWORD)
    print("Waiting for response...\n")
    time.sleep(5)
finally:
    driver.quit()
