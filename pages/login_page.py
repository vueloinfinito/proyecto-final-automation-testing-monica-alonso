"""Page Object de la pantalla de login de SauceDemo."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.config import BASE_URL


class LoginPage(BasePage):
    URL = BASE_URL

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def load(self) -> "LoginPage":
        """Abre la página de login."""
        return self.open(self.URL)

    def login(self, username: str, password: str) -> None:
        """Completa el formulario y presiona Login."""
        self.log.info("Intentando login con usuario '%s'", username or "<vacío>")
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def error_message(self) -> str:
        """Texto del mensaje de error que muestra la pantalla de login."""
        return self.text_of(self.ERROR_MESSAGE)

    def is_login_form_visible(self) -> bool:
        return self.is_visible(self.LOGIN_BUTTON)
