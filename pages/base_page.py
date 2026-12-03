"""Clase base de todos los Page Objects.

Concentra las interacciones genéricas con el navegador (esperar, hacer clic,
escribir, leer texto) para que las páginas concretas solo declaren sus
localizadores y las acciones propias de cada pantalla.
"""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import DEFAULT_TIMEOUT
from utils.logger import get_logger


class BasePage:
    """Acciones comunes con esperas explícitas y registro en el log."""

    def __init__(self, driver, timeout: int = DEFAULT_TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.log = get_logger(self.__class__.__name__)

    # --- Navegación --------------------------------------------------------
    def open(self, url: str):
        """Abre una URL y devuelve la propia página para encadenar llamadas."""
        self.log.info("Abriendo %s", url)
        self.driver.get(url)
        return self

    def wait_for_url_contains(self, fragment: str) -> None:
        """Espera a que la URL actual contenga el fragmento indicado."""
        self.wait.until(EC.url_contains(fragment))

    # --- Búsqueda de elementos --------------------------------------------
    def find(self, locator):
        """Devuelve el elemento cuando es visible."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Devuelve todos los elementos que coinciden (espera al menos uno)."""
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def is_visible(self, locator, timeout: int = 3) -> bool:
        """Indica si el elemento aparece visible dentro del tiempo dado."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    # --- Acciones ------------------------------------------------------------
    def click(self, locator) -> None:
        self.log.info("Clic en %s", locator)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text: str) -> None:
        """Limpia el campo y escribe el texto (acepta cadena vacía)."""
        self.log.info("Escribiendo en %s (%d caracteres)", locator, len(text))
        field = self.find(locator)
        field.clear()
        field.send_keys(text)

    def text_of(self, locator) -> str:
        return self.find(locator).text

    @property
    def current_url(self) -> str:
        return self.driver.current_url
