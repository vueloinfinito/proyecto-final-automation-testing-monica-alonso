"""Pruebas del flujo de compra (checkout) de SauceDemo."""

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_reader import read_json

CHECKOUT_DATA = read_json("checkout_cases.json")
VALID_CUSTOMER = CHECKOUT_DATA["valid_customer"]
INVALID_CUSTOMERS = CHECKOUT_DATA["invalid_customers"]


def _go_to_checkout_form(inventory_page) -> tuple[CheckoutPage, str]:
    """Agrega el primer producto, abre el carrito e inicia el checkout."""
    product_name = inventory_page.add_first_product_to_cart()
    inventory_page.open_cart()
    CartPage(inventory_page.driver).wait_until_loaded().start_checkout()
    return CheckoutPage(inventory_page.driver), product_name


@pytest.mark.ui
def test_compra_completa_muestra_confirmacion(inventory_page):
    """Flujo completo: producto -> carrito -> datos -> resumen -> finalizar."""
    checkout, product_name = _go_to_checkout_form(inventory_page)

    checkout.fill_customer_info(
        VALID_CUSTOMER["first_name"],
        VALID_CUSTOMER["last_name"],
        VALID_CUSTOMER["postal_code"],
    )
    assert checkout.summary_item_names() == [product_name]
    assert checkout.summary_total().startswith("Total: $")

    checkout.finish()
    assert checkout.confirmation_message() == "Thank you for your order!"


@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.parametrize(
    "case", INVALID_CUSTOMERS, ids=[c["case_id"] for c in INVALID_CUSTOMERS]
)
def test_checkout_con_datos_incompletos_muestra_error(inventory_page, case):
    """Si falta un dato obligatorio, el checkout muestra el error y no avanza."""
    checkout, _product_name = _go_to_checkout_form(inventory_page)

    checkout.fill_customer_info(
        case["first_name"], case["last_name"], case["postal_code"]
    )
    assert case["expected_message"] in checkout.error_message()
    assert "checkout-step-two" not in checkout.current_url
