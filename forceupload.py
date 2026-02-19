import time
from datetime import datetime
import ctypes
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Prevent system from sleeping (Windows only)
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002
ctypes.windll.kernel32.SetThreadExecutionState(
    ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
)

# Paths and driver setup
driver_path = r"C:\Users\Administrator\PycharmProjects\CjProjects\chromedriver-win64\chromedriver-win64\chromedriver.exe"
service = Service(driver_path)
options = Options()
options.add_argument("--start-maximized")

# Optional: Log to file
def log(message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_message = f"[{timestamp}] {message}"
    print(log_message)
    with open("script_log.txt", "a") as f:
        f.write(log_message + "\n")

# Main function
def perform_actions():
    log("Starting new script run...")
    driver = webdriver.Chrome(service=service, options=options)
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://ford.rantcell.com/")

        # 1. Click LOGIN link
        login_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "LOGIN")))
        login_link.click()
        log("Clicked LOGIN link.")

        # 2. Enter username
        email_field = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="email"]')))
        email_field.send_keys("supportford@rantcell.com")
        log("Entered email.")

        # 3. Enter password
        password_field = wait.until(EC.presence_of_element_located((By.ID, "password")))
        password_field.send_keys("Megron@1")
        log("Entered password.")

        # 4. Click login button
        login_button = wait.until(EC.element_to_be_clickable((By.ID, "loginbutton")))
        login_button.click()
        log("Clicked login button.")

        # 5. Wait 30 seconds
        log("Waiting 30 seconds after login...")
        time.sleep(30)

        # 6. Click menu item
        menu_item = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body//div[1]/div[1]/aside/section/ul/li[7]/a/span')))
        menu_item.click()
        log("Clicked menu item.")

        time.sleep(30)

        # 7. Click dropdown button
        dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="tableView"]/div[2]/div/div[1]/div/div/div[2]/div/button')))
        dropdown.click()
        log("Clicked dropdown button.")

        time.sleep(30)

        # 8. Click list item
        list_item = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="tableView"]/div[2]/div/div[1]/div/div/div[2]/div/ul/li[13]/a')))
        list_item.click()
        log("Clicked list item.")

        time.sleep(60)

        # 9. Click modal button
        modal_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="forceuploadmodal"]/div/div/div[3]/div/a')))
        modal_button.click()
        log("Clicked force upload button.")

        time.sleep(60)

        log("Script run completed successfully.")

    except Exception as e:
        log(f"Error during script execution: {e}")
    finally:
        driver.quit()
        log("Closed browser.")

# Loop the script every 15 minutes
while True:
    perform_actions()
    log("Waiting 15 minutes before next run...\n")
    time.sleep(15 * 60)
