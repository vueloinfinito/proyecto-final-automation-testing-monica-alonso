"""Prueba de demostración para ver las capturas de fallo en el reporte.

Está desactivada por defecto para que la suite normal quede 100 % en verde.
Para generar evidencia de una falla (captura + log + reporte HTML):

    RUN_FAILURE_DEMO=1 pytest -m demo_failure          (Linux / macOS)
    $env:RUN_FAILURE_DEMO=1; pytest -m demo_failure     (PowerShell)
"""

import os

import pytest


@pytest.mark.ui
@pytest.mark.demo_failure
@pytest.mark.skipif(
    os.getenv("RUN_FAILURE_DEMO") != "1",
    reason="Falla intencional: se activa con RUN_FAILURE_DEMO=1",
)
def test_demo_falla_intencional_genera_captura(inventory_page):
    """Espera un título inexistente a propósito para forzar el fallo."""
    assert inventory_page.title_text() == "Título que no existe", (
        "Falla intencional para comprobar la captura de pantalla automática."
    )
