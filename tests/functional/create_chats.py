import os
import time

from pathlib import Path
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from login import login

load_dotenv(Path(__file__).resolve().parent / ".env")

URL = os.environ["ODYSSEUS_TEST_BASE_URL"]
TIMEOUT = int(os.environ["ODYSSEUS_TEST_TIMEOUT"])
USERNAME = os.environ["ODYSSEUS_TEST_USERNAME"]
PASSWORD = os.environ["ODYSSEUS_TEST_PASSWORD"]

MESSAGE = "Explain what artificial intelligence is."
REPETITIONS = 10

driver = webdriver.Firefox()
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