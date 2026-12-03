"""Page Object del proceso de checkout de SauceDemo (3 pasos)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # Paso 1: datos del comprador
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    # Paso 2: resumen de la compra
    SUMMARY_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")

    # Paso 3: confirmación
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Completa el formulario del paso 1 y presiona Continue."""
        self.log.info("Completando datos del comprador")
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)
        self.click(self.CONTINUE_BUTTON)

    def error_message(self) -> str:
        return self.text_of(self.ERROR_MESSAGE)

    def summary_item_names(self) -> list[str]:
        """Productos listados en el resumen (paso 2)."""
        self.wait_for_url_contains("checkout-step-two")
        return [element.text for element in self.find_all(self.SUMMARY_ITEM_NAME)]

    def summary_total(self) -> str:
        return self.text_of(self.SUMMARY_TOTAL)

    def finish(self) -> None:
        self.click(self.FINISH_BUTTON)

    def confirmation_message(self) -> str:
        return self.text_of(self.COMPLETE_HEADER)
