"""Page Object del catálogo de productos (inventory) de SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    URL_FRAGMENT = "/inventory.html"

    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    ITEM_BUTTON = (By.CSS_SELECTOR, "button.btn_inventory")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    # --- Estado de la página ---------------------------------------------------
    def wait_until_loaded(self) -> "InventoryPage":
        """Espera la URL de inventario y el encabezado 'Products'."""
        self.wait_for_url_contains(self.URL_FRAGMENT)
        self.find(self.TITLE)
        return self

    def title_text(self) -> str:
        return self.text_of(self.TITLE)

    def page_title(self) -> str:
        """Título de la pestaña del navegador."""
        return self.driver.title

    def has_menu_button(self) -> bool:
        return self.is_visible(self.MENU_BUTTON)

    def has_sort_dropdown(self) -> bool:
        return self.is_visible(self.SORT_DROPDOWN)

    # --- Lectura de productos -----------------------------------------------
    def products(self):
        return self.find_all(self.ITEMS)

    def product_names(self) -> list[str]:
        return [
            item.find_element(*self.ITEM_NAME).text for item in self.products()
        ]

    def product_prices(self) -> list[float]:
        """Precios como números (quita el símbolo '$')."""
        return [
            float(item.find_element(*self.ITEM_PRICE).text.replace("$", ""))
            for item in self.products()
        ]

    def first_product(self) -> tuple[str, str]:
        """Nombre y precio (con '$') del primer producto del listado."""
        first = self.products()[0]
        return (
            first.find_element(*self.ITEM_NAME).text,
            first.find_element(*self.ITEM_PRICE).text,
        )

    # --- Acciones ------------------------------------------------------------
    def sort_by(self, visible_text: str) -> None:
        """Ordena el listado, p. ej. 'Price (low to high)'."""
        self.log.info("Ordenando productos por '%s'", visible_text)
        Select(self.find(self.SORT_DROPDOWN)).select_by_visible_text(visible_text)

    def _button_of(self, product_name: str):
        """Botón Add/Remove del producto cuyo nombre coincide exactamente."""
        for item in self.products():
            if item.find_element(*self.ITEM_NAME).text == product_name:
                return item.find_element(*self.ITEM_BUTTON)
        raise AssertionError(f"No existe el producto '{product_name}' en el catálogo.")

    def add_to_cart(self, product_name: str) -> None:
        self.log.info("Agregando '%s' al carrito", product_name)
        button = self._button_of(product_name)
        self.wait.until(lambda _driver: button.is_enabled())
        button.click()

    def add_first_product_to_cart(self) -> str:
        """Agrega el primer producto y devuelve su nombre."""
        name, _price = self.first_product()
        self.add_to_cart(name)
        return name

    def cart_count(self) -> int:
        """Número que muestra el badge del carrito (0 si no está visible)."""
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self) -> None:
        self.click(self.CART_LINK)

    def logout(self) -> None:
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
