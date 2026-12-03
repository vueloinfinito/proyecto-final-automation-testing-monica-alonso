"""Pruebas del catálogo de productos de SauceDemo."""

import pytest

EXPECTED_PRODUCT_COUNT = 6  # el catálogo de standard_user siempre tiene 6 productos

SORT_CASES = [
    ("Price (low to high)", False),
    ("Price (high to low)", True),
]


@pytest.mark.ui
def test_catalogo_muestra_encabezado_y_controles(inventory_page):
    """El catálogo muestra título, menú y selector de orden."""
    assert "/inventory.html" in inventory_page.current_url
    assert inventory_page.page_title() == "Swag Labs"
    assert inventory_page.title_text() == "Products"
    assert inventory_page.has_menu_button(), "El botón del menú no está visible."
    assert inventory_page.has_sort_dropdown(), "El filtro de ordenamiento no está visible."


@pytest.mark.ui
def test_catalogo_lista_productos_con_nombre_y_precio(inventory_page):
    """Hay 6 productos y el primero tiene nombre y precio con formato '$'."""
    names = inventory_page.product_names()
    assert len(names) == EXPECTED_PRODUCT_COUNT, (
        f"Se esperaban {EXPECTED_PRODUCT_COUNT} productos y hay {len(names)}."
    )

    name, price = inventory_page.first_product()
    assert name, "El primer producto no tiene nombre."
    assert price.startswith("$"), f"Formato de precio inesperado: {price}"
    inventory_page.log.info("Primer producto: %s | %s", name, price)


@pytest.mark.ui
@pytest.mark.parametrize("option, descending", SORT_CASES)
def test_catalogo_ordena_por_precio(inventory_page, option, descending):
    """Al ordenar por precio, el listado queda ordenado en el sentido elegido."""
    inventory_page.sort_by(option)
    prices = inventory_page.product_prices()
    assert prices == sorted(prices, reverse=descending), (
        f"Con '{option}' los precios deberían estar ordenados: {prices}"
    )
