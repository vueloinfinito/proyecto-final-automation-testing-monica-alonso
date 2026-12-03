"""Pruebas de login y logout de SauceDemo (data-driven desde CSV)."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_csv

LOGIN_CASES = read_csv("login_cases.csv")


def _as_param(case: dict):
    """Convierte una fila del CSV en parámetro de pytest (negativos marcados)."""
    marks = [pytest.mark.negative] if case["expected"] == "error" else []
    return pytest.param(case, id=case["case_id"], marks=marks)


@pytest.mark.ui
@pytest.mark.parametrize("case", [_as_param(c) for c in LOGIN_CASES])
def test_login_con_distintos_datos(login_page, case):
    """Login con cada conjunto de datos de data/login_cases.csv.

    Las filas con expected=success deben llegar al inventario; las de
    expected=error deben mostrar el mensaje indicado y quedarse en el login.
    """
    login_page.login(case["username"], case["password"])

    if case["expected"] == "success":
        inventory = InventoryPage(login_page.driver).wait_until_loaded()
        assert inventory.title_text() == "Products"
    else:
        assert case["expected_message"] in login_page.error_message()
        assert "/inventory.html" not in login_page.current_url


@pytest.mark.ui
def test_logout_vuelve_al_login(inventory_page):
    """Cerrar sesión desde el menú lleva de nuevo al formulario de login."""
    inventory_page.logout()
    assert "/inventory.html" not in inventory_page.current_url
    assert LoginPage(inventory_page.driver).is_login_form_visible()
