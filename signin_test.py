# signin_test.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

EMAIL = "your_test_email@mail.com"  # <-- put a real existing test email
PASSWORD = "Test1234!"              # <-- the same password

URL = "https://www.confirmoo.com/auth/login/"      # <-- put the real login page

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

try:
    driver.get(URL)
    time.sleep(2)

    # Fill login form
    driver.find_element(By.NAME, "email").send_keys(EMAIL)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)

    # Click Sign in
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    print("\n--- SIGN-IN TEST ---")
    print("Email:", EMAIL)
    print("Password:", PASSWORD)
    print("Waiting for response...\n")

    time.sleep(5)

finally:
    driver.quit()
