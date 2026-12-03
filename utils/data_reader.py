"""Lectura de datos de prueba desde archivos externos (CSV y JSON)."""

import csv
import json

from utils.config import DATA_DIR


def read_csv(filename: str) -> list[dict]:
    """Devuelve las filas de data/<filename> como lista de diccionarios."""
    with open(DATA_DIR / filename, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def read_json(filename: str):
    """Devuelve el contenido de data/<filename> ya convertido a Python."""
    with open(DATA_DIR / filename, encoding="utf-8") as file:
        return json.load(file)
