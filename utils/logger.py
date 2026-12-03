"""Logger común del framework.

Todos los módulos piden su logger con ``get_logger(__name__)``. Los mensajes
se escriben en ``logs/test_run.log`` y, como se propagan al logger raíz,
pytest también los muestra en consola (``log_cli``) y los adjunta al reporte
HTML de los tests fallidos.
"""

import logging

from utils.config import LOGS_DIR

LOG_FILE = LOGS_DIR / "test_run.log"
LOG_FORMAT = "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"
_ROOT_NAME = "framework"
_configured = False


def _configure_once() -> logging.Logger:
    """Crea el handler de archivo una sola vez para evitar líneas duplicadas."""
    global _configured
    root = logging.getLogger(_ROOT_NAME)
    if not _configured:
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setFormatter(logging.Formatter(LOG_FORMAT))
        root.addHandler(file_handler)
        root.setLevel(logging.DEBUG)
        _configured = True
    return root


def get_logger(name: str) -> logging.Logger:
    """Devuelve un logger hijo de ``framework`` con el nombre indicado."""
    _configure_once()
    return logging.getLogger(f"{_ROOT_NAME}.{name}")
