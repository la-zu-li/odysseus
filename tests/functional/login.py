from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def login(driver, wait, username, password):
    print("Logging in...")

    username_field = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "username")
        )
    )

    password_field = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "password")
        )
    )

    username_field.clear()
    username_field.send_keys(username)

    password_field.clear()
    password_field.send_keys(password)

    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "submitBtn")
        )
    ).click()

    def check_login(d):
        for error in d.find_elements(By.ID, "error"):
            if error.is_displayed() and error.text.strip():
                raise RuntimeError(f"Login failed: {error.text}")

        if d.find_elements(By.ID, "totp-input"):
            raise RuntimeError("Two-factor authentication required.")

        return EC.presence_of_element_located(
            (By.ID, "sidebar-new-chat-btn")
        )(d)

    wait.until(check_login)

    print("Login successful!")
    print("Waiting for application to load...")

    wait.until(
        EC.invisibility_of_element_located(
            (By.ID, "app-loader")
        )
    )

    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "sidebar-new-chat-btn")
        )
    )

    print("Application ready!")