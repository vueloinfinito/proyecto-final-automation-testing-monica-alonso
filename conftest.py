"""Fixtures compartidos, logging y evidencias automáticas de Pytest.

- ``driver``: un Chrome nuevo por cada test (tests independientes).
- ``login_page`` / ``inventory_page``: atajos que dejan la UI en un estado conocido.
- Hook de reporte: registra el resultado de cada test y, si una prueba de UI
  falla, guarda una captura ``<fecha_hora>_<nombre_test>.png`` y la incrusta
  en el reporte HTML.

Los imports de Selenium y de los Page Objects son perezosos para que las
pruebas de API puedan ejecutarse sin abrir ni requerir el navegador.
"""

import base64
from datetime import datetime

import pytest

from utils.config import (
    HEADLESS,
    SCREENSHOTS_DIR,
    STANDARD_PASSWORD,
    STANDARD_USER,
)
from utils.logger import get_logger

log = get_logger("conftest")


# --- Configuración del reporte HTML -----------------------------------------
@pytest.hookimpl(optionalhook=True)
def pytest_html_report_title(report):
    report.title = "Reporte de automatización - Mónica Alonso"


@pytest.hookimpl(trylast=True)
def pytest_configure(config):
    """Agrega datos del proyecto a la tabla 'Environment' del reporte."""
    try:
        from pytest_metadata.plugin import metadata_key

        config.stash[metadata_key]["Proyecto"] = "Framework de automatización QA"
        config.stash[metadata_key]["Alumna"] = "Mónica Alonso"
        config.stash[metadata_key]["UI"] = "SauceDemo (Selenium)"
        config.stash[metadata_key]["API"] = "JSONPlaceholder (Requests)"
    except Exception:  # sin pytest-metadata el reporte funciona igual
        pass


# --- Fixtures ----------------------------------------------------------------
@pytest.fixture(autouse=True)
def log_test_boundaries(request):
    """Deja en el log una línea al comenzar y otra al terminar cada test."""
    log.info("========== INICIO: %s", request.node.nodeid)
    yield
    log.info("========== FIN: %s", request.node.nodeid)


@pytest.fixture
def driver():
    """Abre un Chrome nuevo para cada test y lo cierra al terminar."""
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
def login_page(driver):
    """Pantalla de login ya abierta."""
    from pages.login_page import LoginPage

    return LoginPage(driver).load()


@pytest.fixture
def inventory_page(login_page):
    """Catálogo de productos con una sesión de standard_user ya iniciada."""
    from pages.inventory_page import InventoryPage

    login_page.login(STANDARD_USER, STANDARD_PASSWORD)
    return InventoryPage(login_page.driver).wait_until_loaded()


# --- Evidencias ------------------------------------------------------------
def _save_screenshot(browser, test_name: str):
    """Guarda la captura con fecha/hora y nombre del test; devuelve la ruta."""
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in test_name)
    path = SCREENSHOTS_DIR / f"{timestamp}_{safe_name[:120]}.png"
    browser.save_screenshot(str(path))
    return path


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Registra el resultado de cada test y adjunta la captura si falla la UI."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        log.info("RESULTADO %s -> %s (%.2f s)",
                 item.name, report.outcome.upper(), report.duration)

    if report.when in ("setup", "call") and report.failed:
        browser = item.funcargs.get("driver")
        if browser is None:  # prueba de API: no hay navegador
            return
        try:
            path = _save_screenshot(browser, item.name)
        except Exception:
            log.exception("No se pudo guardar la captura de %s", item.name)
            return
        log.error("Test fallido: %s | URL: %s | Captura: %s",
                  item.name, browser.current_url, path)

        try:
            from pytest_html import extras
        except ImportError:  # sin pytest-html solo queda el archivo en disco
            return
        report.extras = getattr(report, "extras", [])
        encoded = base64.b64encode(path.read_bytes()).decode()
        report.extras.append(extras.png(encoded, name=path.name))
        report.extras.append(extras.url(browser.current_url, name="URL al fallar"))
