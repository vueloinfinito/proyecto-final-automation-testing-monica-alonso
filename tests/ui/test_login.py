"""Pruebas de login y logout de SauceDemo."""

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import STANDARD_PASSWORD, STANDARD_USER


def test_login_exitoso_redirige_al_inventario(login_page):
    """Con credenciales válidas se llega al inventario."""
    login_page.login(STANDARD_USER, STANDARD_PASSWORD)

    inventory = InventoryPage(login_page.driver).wait_until_loaded()
    assert "/inventory.html" in inventory.current_url
    assert inventory.page_title() == "Swag Labs"
    assert inventory.title_text() == "Products"


def test_logout_vuelve_al_login(inventory_page):
    """Cerrar sesión desde el menú lleva de nuevo al formulario de login."""
    inventory_page.logout()
    assert "/inventory.html" not in inventory_page.current_url
    assert LoginPage(inventory_page.driver).is_login_form_visible()
