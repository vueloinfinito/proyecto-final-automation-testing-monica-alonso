"""Configuración central del framework.

Todos los valores que pueden cambiar entre equipos o entornos (URLs, modo
headless, carpetas de evidencias) viven acá, y se pueden sobrescribir con
variables de entorno sin tocar el código.
"""

import os
from pathlib import Path

# --- Carpetas del proyecto -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
LOGS_DIR = BASE_DIR / "logs"

# --- Aplicaciones bajo prueba ----------------------------------------------
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")
API_BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")

# Credenciales públicas de la aplicación de práctica SauceDemo.
STANDARD_USER = "standard_user"
STANDARD_PASSWORD = "secret_sauce"

# --- Ejecución -------------------------------------------------------------
# HEADLESS=true ejecuta Chrome sin ventana (es lo que se usa en GitHub Actions).
HEADLESS = os.getenv("HEADLESS", "false").strip().lower() in {"1", "true", "yes"}
DEFAULT_TIMEOUT = 10  # segundos de espera explícita para la UI
API_TIMEOUT = 10  # segundos de timeout para cada petición HTTP
