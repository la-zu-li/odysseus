import os

from dotenv import load_dotenv

load_dotenv()

URL = os.getenv("ODYSSEUS_TEST_BASE_URL", "http://127.0.0.1:8000/")
TIMEOUT = float(os.getenv("ODYSSEUS_TEST_TIMEOUT", "900"))
USERNAME = os.getenv("ODYSSEUS_TEST_USERNAME")
PASSWORD = os.getenv("ODYSSEUS_TEST_PASSWORD")
BROWSER = os.getenv("ODYSSEUS_TEST_BROWSER", "firefox")
