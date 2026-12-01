
import os
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
TEST_USER = os.getenv("TEST_USER")

@pytest.fixture
def browser():
    if not BASE_URL:
        pytest.fail("BASE_URL belum diatur")

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

def test_staging_page(browser):
    browser.get(BASE_URL)
    assert browser.current_url.startswith("http")

def test_test_user_configured():
    assert TEST_USER, "TEST_USER belum diatur"
