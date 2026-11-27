import os
import time

from pathlib import Path
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

from login import login

load_dotenv(Path(__file__).resolve().parent / ".env")

URL = os.environ["ODYSSEUS_TEST_BASE_URL"]
TIMEOUT = int(os.environ["ODYSSEUS_TEST_TIMEOUT"])
USERNAME = os.environ["ODYSSEUS_TEST_USERNAME"]
PASSWORD = os.environ["ODYSSEUS_TEST_PASSWORD"]

LIMIT = 10
INTERVAL = 2

driver = webdriver.Firefox()
driver.maximize_window()
driver.get(URL)

wait = WebDriverWait(
    driver,
    TIMEOUT,
    poll_frequency=0.3,
    ignored_exceptions=(StaleElementReferenceException,)
)


def expand_chats():
    section = wait.until(
        EC.presence_of_element_located(
            (By.ID, "sessions-section")
        )
    )

    if "collapsed" in section.get_attribute("class").split():
        section.find_element(
            By.CSS_SELECTOR, ".section-collapse-btn"
        ).click()

        wait.until(
            lambda d: "collapsed" not in d.find_element(
                By.ID, "sessions-section"
            ).get_attribute("class").split()
        )


def open_menu(selector):
    def attempt(d):
        return d.execute_script("""
            const chat = document.querySelector(arguments[0]);

            if (!chat) return false;

            chat.scrollIntoView({
                block: 'center',
                inline: 'nearest'
            });

            const button = chat.querySelector(
                '.session-menu-btn'
            );

            if (!button || button.disabled) return false;

            button.click();

            return true;
        """, selector)

    wait.until(attempt)


def click_archive():
    xpath = (
        "//div[contains(@class,'session-dropdown-menu')]"
        "//div[contains(@class,'dropdown-item-compact')]"
        "[span[normalize-space(.)='Archive']]"
    )

    def attempt(d):
        elements = d.find_elements(By.XPATH, xpath)

        for element in elements:
            if element.is_displayed():
                d.execute_script(
                    "arguments[0].click();",
                    element
                )
                return True

        return False

    wait.until(attempt)


def get_chats():
    return driver.execute_script("""
        return Array.from(
            document.querySelectorAll(
                '.session-item[data-session-id]'
            )
        )
        .filter(e => e.getClientRects().length > 0)
        .map(e => ({
            id: e.dataset.sessionId,
            title: e.innerText.trim()
        }));
    """)


try:
    login(driver, wait, USERNAME, PASSWORD)

    expand_chats()

    time.sleep(1)

    chats = get_chats()[:LIMIT]
    total = len(chats)

    print(f"\nChats found: {total}")

    if not chats:
        raise SystemExit("No chats found.")

    for i, chat in enumerate(chats, 1):
        print(f"{i}. {chat['title']}")

    completed = 0
    start_time = time.monotonic()

    for i, chat in enumerate(chats, 1):

        chat_id = chat["id"]

        selector = (
            f'.session-item[data-session-id="{chat_id}"]'
        )

        print(f"\n[{i}/{total}] {chat['title']}")

        expand_chats()

        wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, selector)
            )
        )

        print("Opening menu...")
        open_menu(selector)

        print("Clicking Archive...")
        click_archive()

        wait.until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, selector)
            )
        )

        completed += 1

        print(f"[{i}/{total}] Archived!")

        time.sleep(INTERVAL)

    duration = time.monotonic() - start_time

    print("\n==========================")
    print("Automation completed!")
    print(f"Chats archived: {completed}/{total}")
    print(f"Total time: {duration:.2f} seconds")
    print("==========================")

except Exception as error:
    print(f"\nError: {type(error).__name__}")
    print(error)

    driver.save_screenshot("archive_error.png")
    print("Screenshot saved to archive_error.png")

finally:
    input("\nPress Enter to close: ")
    driver.quit()