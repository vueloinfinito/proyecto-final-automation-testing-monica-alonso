"""Page Object del carrito de compras de SauceDemo."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    URL_FRAGMENT = "/cart.html"

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button.cart_button")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def wait_until_loaded(self) -> "CartPage":
        self.wait_for_url_contains(self.URL_FRAGMENT)
        return self

    def item_names(self) -> list[str]:
        """Nombres de los productos presentes en el carrito (lista vacía si no hay)."""
        return [
            item.find_element(*self.ITEM_NAME).text
            for item in self.driver.find_elements(*self.CART_ITEMS)
        ]

    def remove_item(self, product_name: str) -> None:
        """Quita un producto del carrito y espera a que desaparezca de la lista."""
        self.log.info("Quitando '%s' del carrito", product_name)
        for item in self.driver.find_elements(*self.CART_ITEMS):
            if item.find_element(*self.ITEM_NAME).text == product_name:
                item.find_element(*self.REMOVE_BUTTON).click()
                self.wait.until(lambda _driver: product_name not in self.item_names())
                return
        raise AssertionError(f"'{product_name}' no está en el carrito.")

    def start_checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)

    def continue_shopping(self) -> None:
        self.click(self.CONTINUE_SHOPPING_BUTTON)
