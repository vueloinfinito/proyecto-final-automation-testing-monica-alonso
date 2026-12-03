"""Pruebas del carrito de compras de SauceDemo."""

import pytest

from pages.cart_page import CartPage


@pytest.mark.ui
def test_agregar_primer_producto_actualiza_badge_y_carrito(inventory_page):
    """Agregar el primer producto sube el contador y lo muestra en el carrito."""
    product_name = inventory_page.add_first_product_to_cart()
    assert inventory_page.cart_count() == 1, "El contador del carrito debería ser 1."

    inventory_page.open_cart()
    cart = CartPage(inventory_page.driver).wait_until_loaded()
    assert cart.item_names() == [product_name]


@pytest.mark.ui
def test_agregar_dos_productos_los_lista_en_el_carrito(inventory_page):
    """Dos productos agregados quedan en el carrito en el mismo orden."""
    names = inventory_page.product_names()[:2]
    for name in names:
        inventory_page.add_to_cart(name)
    assert inventory_page.cart_count() == 2

    inventory_page.open_cart()
    cart = CartPage(inventory_page.driver).wait_until_loaded()
    assert cart.item_names() == names


@pytest.mark.ui
def test_quitar_producto_desde_el_carrito_lo_elimina(inventory_page):
    """Quitar un producto desde el carrito lo elimina de la lista."""
    product_name = inventory_page.add_first_product_to_cart()
    inventory_page.open_cart()
    cart = CartPage(inventory_page.driver).wait_until_loaded()
    assert product_name in cart.item_names()

    cart.remove_item(product_name)
    assert cart.item_names() == []
