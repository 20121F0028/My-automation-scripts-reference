from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from datetime import datetime

# Logging function
def log(message):
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}")

# Path to your ChromeDriver
driver_path = r"C:\Users\Administrator\PycharmProjects\CjProjects\chromedriver-win64\chromedriver-win64\chromedriver.exe"

# Chrome options
options = Options()
options.add_argument("--start-maximized")

# Setup driver
service = Service(driver_path)
driver = webdriver.Chrome(service=service, options=options)
wait = WebDriverWait(driver, 15)

try:
    # 1. Open site
    driver.get("https://bt.rantcell.com")
    log("Opened https://bt.rantcell.com")

    # 2. Click LOGIN link
    login_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "LOGIN")))
    login_link.click()
    log("Clicked LOGIN link")

    # 3. Enter username
    email_field = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="email"]')))
    email_field.send_keys("btsupport@rantcell.com")
    log("Entered email.")

    # 4. Enter password
    password_field = wait.until(EC.presence_of_element_located((By.ID, "password")))
    password_field.send_keys("Megron@1")
    log("Entered password.")

    # 5. Click login button
    login_button = wait.until(EC.element_to_be_clickable((By.ID, "loginbutton")))
    login_button.click()
    log("Clicked login button.")

    # 6. Wait for login to complete
    log("Waiting 10 seconds after login...")
    time.sleep(10)

    # 7. Click menu item
    menu_item = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body//div[1]/div[1]/aside/section/ul/li[7]/a/span')))
    menu_item.click()
    log("Clicked menu item.")

    # 8. Click dropdown button
    dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="tableView"]/div[2]/div/div[1]/div/div/div[2]/div/button')))
    dropdown.click()
    log("Clicked dropdown button.")

    # 9. Wait a bit to allow list to load
    time.sleep(3)

    # 10. Click the first item in dropdown
    table_item = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="tableView"]/div[2]/div/div[1]/div/div/div[2]/div/ul/li[1]/a')))
    table_item.click()
    log("Clicked the table item (li[1]/a).")

    # 11. Click the checkbox/button with id 'pingtestChk'
    ping_test_chk = wait.until(EC.element_to_be_clickable((By.ID, 'pingtestChk')))
    ping_test_chk.click()
    log("Clicked element with id='pingtestChk'.")

    # 12. Click the ping test button
    ping_test_btn = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="pingtest"]/div/div/div[3]/a[1]')))
    ping_test_btn.click()
    log("Clicked ping test button using XPath.")

    # 13. Click scheduled task link using updated XPath
    scheduled_task_btn = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="scheduledtask"]/div/div/div[3]/div/a[1]')))
    scheduled_task_btn.click()
    log("Clicked scheduled task link using updated XPath.")

    # 14. Optional wait to observe result
    log("Waiting 10 seconds to observe result...")
    time.sleep(10)

finally:
    driver.quit()
    log("Closed browser.")
