"""Cliente HTTP mínimo para las pruebas de API (basado en requests)."""

import requests

from utils.config import API_BASE_URL, API_TIMEOUT
from utils.logger import get_logger


class ApiClient:
    """Envuelve ``requests.Session`` y registra cada petición en el log."""

    def __init__(self, base_url: str = API_BASE_URL, timeout: int = API_TIMEOUT):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.log = get_logger("ApiClient")

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        """Envía la petición y deja en el log método, URL, datos y resultado."""
        url = f"{self.base_url}{path}"
        self.log.info("-> %s %s | params=%s json=%s",
                      method.upper(), url, kwargs.get("params"), kwargs.get("json"))
        response = self.session.request(method, url, timeout=self.timeout, **kwargs)
        self.log.info("<- %s %s | %d en %.0f ms",
                      method.upper(), url, response.status_code,
                      response.elapsed.total_seconds() * 1000)
        return response

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs) -> requests.Response:
        return self.request("PUT", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.request("DELETE", path, **kwargs)

    def close(self) -> None:
        self.session.close()
