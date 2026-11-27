"""Selenium functional tests for Odysseus requirement RF02.

Run against a running Odysseus instance with:
        pytest -q tests/functional/rf02.py

Set ODYSSEUS_TEST_BASE_URL, ODYSSEUS_TEST_USERNAME, and
ODYSSEUS_TEST_PASSWORD when the instance requires authentication.
Firefox and Selenium Manager must be available on the test machine.
"""

from __future__ import annotations

import os
import time
from typing import Literal

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

load_dotenv()


BASE_URL = os.getenv("ODYSSEUS_TEST_BASE_URL", "http://127.0.0.1:8000/")
WAIT_SECONDS = float(os.getenv("ODYSSEUS_TEST_TIMEOUT", "900"))
USERNAME = os.getenv("ODYSSEUS_TEST_USERNAME")
PASSWORD = os.getenv("ODYSSEUS_TEST_PASSWORD")
BROWSER = os.getenv("ODYSSEUS_TEST_BROWSER", "firefox")


def _visible_text(element) -> str:
    bodies = element.find_elements(By.CSS_SELECTOR, ".body")
    return (bodies[0] if bodies else element).text.strip()


def get_driver_builder():
    lookup = {
        "firefox": webdriver.Firefox,
        "chrome": webdriver.Chrome,
        "safari": webdriver.Safari,
    }
    return lookup.get(BROWSER, webdriver.Firefox)


@pytest.fixture
def setup():
    with get_driver_builder()() as driver:
        driver.set_window_size(1440, 1000)
        wait = WebDriverWait(driver, WAIT_SECONDS)

        driver.get(BASE_URL)
        page_state = wait.until(
            lambda browser: (
                "chat"
                if browser.find_elements(By.ID, "message")
                else "login" if browser.find_elements(By.ID, "authForm") else False
            )
        )

        if page_state == "login":
            if not USERNAME or not PASSWORD:
                pytest.skip(
                    "Odysseus requires login; set ODYSSEUS_TEST_USERNAME and "
                    "ODYSSEUS_TEST_PASSWORD to run this test."
                )

            driver.find_element(By.ID, "username").send_keys(USERNAME)
            driver.find_element(By.ID, "password").send_keys(PASSWORD)
            driver.find_element(By.ID, "submitBtn").click()
            wait.until(lambda browser: browser.find_elements(By.ID, "message"))

        yield driver, wait


def _chat_messages(driver, role: Literal["user", "ai"]):
    return driver.find_elements(By.CSS_SELECTOR, f"#chat-history .msg-{role}")


def _send_and_wait_for_reply(driver, wait, text: str):
    user_count = len(_chat_messages(driver, "user"))
    assistant_count = len(_chat_messages(driver, "ai"))

    composer = driver.find_element(By.ID, "message")
    composer.send_keys(text)
    assert composer.get_attribute("value") == text

    send_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".send-btn")))
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center', inline: 'center'});",
        send_button,
    )
    send_button.click()

    wait.until(
        lambda browser: len(_chat_messages(browser, "user")) > user_count
        and any(
            _visible_text(message) == text
            for message in _chat_messages(browser, "user")
        )
    )

    def has_complete_reply(browser):
        replies = _chat_messages(browser, "ai")[assistant_count:]
        has_reply = any(_visible_text(reply) for reply in replies)

        is_streaming = bool(
            browser.find_elements(
                By.CSS_SELECTOR,
                '.send-btn[data-mode="streaming"], '
                "#chat-history .msg-ai.streaming, "
                "#chat-history .agent-thread.streaming",
            )
        )
        return has_reply and not is_streaming

    wait.until(
        has_complete_reply,
        message="Timed out waiting for the model's complete response",
    )
    replies = _chat_messages(driver, "ai")[assistant_count:]
    return next(reply for reply in reversed(replies) if _visible_text(reply))


@pytest.mark.serial
@pytest.mark.slow
def test_send_and_receive_message(setup):
    """CT02-01: an authenticated user sends a prompt and receives a reply."""
    driver, wait = setup

    reply = _send_and_wait_for_reply(driver, wait, "Olá, como está o tempo hoje?")

    assert _visible_text(reply), "Odysseus should return a non-empty response."


@pytest.mark.serial
def test_empty_message_is_not_sent(setup):
    """CT02-02: submitting an empty composer must not create chat messages."""
    driver, _ = setup
    user_count = len(_chat_messages(driver, "user"))
    assistant_count = len(_chat_messages(driver, "ai"))

    driver.find_element(By.ID, "message").send_keys(Keys.ENTER)
    time.sleep(1)

    assert len(_chat_messages(driver, "user")) == user_count
    assert len(_chat_messages(driver, "ai")) == assistant_count


@pytest.mark.serial
@pytest.mark.slow
def test_consecutive_messages_are_processed_in_order(setup):
    """CT02-03: each prompt receives its own reply in chronological order."""
    driver, wait = setup

    first_reply = _send_and_wait_for_reply(driver, wait, "Bom dia")
    second_reply = _send_and_wait_for_reply(driver, wait, "Como está?")

    user_messages = _chat_messages(driver, "user")
    assert [_visible_text(message) for message in user_messages[-2:]] == [
        "Bom dia",
        "Como está?",
    ]

    ordered_messages = driver.find_elements(By.CSS_SELECTOR, "#chat-history .msg")
    first_reply_index = ordered_messages.index(first_reply)
    second_reply_index = ordered_messages.index(second_reply)
    first_user_index = ordered_messages.index(user_messages[-2])
    second_user_index = ordered_messages.index(user_messages[-1])

    assert first_user_index < first_reply_index < second_user_index < second_reply_index
