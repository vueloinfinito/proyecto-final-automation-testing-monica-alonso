"""Fixtures compartidos y evidencias automáticas de Pytest."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import (
    HEADLESS,
    SCREENSHOTS_DIR,
    STANDARD_PASSWORD,
    STANDARD_USER,
)
from utils.logger import get_logger

log = get_logger("conftest")


@pytest.fixture
def driver():
    """Abre un Chrome nuevo para cada test y lo cierra al terminar.

    Un navegador por test garantiza que las pruebas sean independientes:
    si una falla, no deja sesión ni carrito sucios para las demás.
    """
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options

    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    # Evita el aviso de Chrome "Cambia tu contraseña" que tapa la página.
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    log.info("Iniciando Chrome (headless=%s)", HEADLESS)
    browser = webdriver.Chrome(options=options)
    browser.set_page_load_timeout(30)
    yield browser
    log.info("Cerrando Chrome")
    browser.quit()


@pytest.fixture
def login_page(driver) -> LoginPage:
    """Pantalla de login ya abierta."""
    return LoginPage(driver).load()


@pytest.fixture
def inventory_page(login_page) -> InventoryPage:
    """Catálogo de productos con una sesión de standard_user ya iniciada."""
    login_page.login(STANDARD_USER, STANDARD_PASSWORD)
    return InventoryPage(login_page.driver).wait_until_loaded()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Guarda una captura de pantalla cuando falla una prueba de UI."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser is not None:
            SCREENSHOTS_DIR.mkdir(exist_ok=True)
            safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in item.name)
            path = SCREENSHOTS_DIR / f"{safe_name}.png"
            browser.save_screenshot(str(path))
            log.error("Test fallido: %s. Captura: %s", item.name, path)
