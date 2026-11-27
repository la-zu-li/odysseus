import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from env import URL, TIMEOUT, USERNAME, PASSWORD
from login import login
from utils import get_driver_builder

MESSAGE = "Explain what artificial intelligence is."
REPETITIONS = 10

driver = get_driver_builder()()
driver.maximize_window()
driver.get(URL)

wait = WebDriverWait(driver, TIMEOUT)


def message_field(driver):
    fields = driver.find_elements(
        By.CSS_SELECTOR, "textarea#message"
    )

    for field in fields:
        if field.is_displayed() and field.is_enabled():
            return field

    return False


def new_chat():
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "sidebar-new-chat-btn")
        )
    ).click()


def send_message(message):
    field = wait.until(message_field)

    field.clear()
    field.send_keys(message)

    wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button.send-btn")
        )
    ).click()


try:
    login(driver, wait, USERNAME, PASSWORD)

    for i in range(REPETITIONS):
        print(f"[{i + 1}/{REPETITIONS}] Creating new chat...")

        new_chat()
        time.sleep(1)

        send_message(MESSAGE)

        print(f"[{i + 1}/{REPETITIONS}] Message sent.")

        time.sleep(2)

    print("Automation completed!")

except Exception as error:
    print(f"Error: {error}")
    driver.save_screenshot("create_error.png")

finally:
    input("Press Enter to close the browser: ")
    driver.quit()
