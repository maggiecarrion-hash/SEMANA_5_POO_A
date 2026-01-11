"""
Repositorio en memoria (historial).

Patrón: Repository (simple).
Encapsulación: el historial se maneja dentro de la clase.
"""

from __future__ import annotations
from typing import List
from convertidor_unidades_app.modelos.conversion import Conversion


class HistorialRepositorioMemoria:
    """Guarda Conversiones en memoria para consulta posterior."""

    def __init__(self) -> None:
        self._historial: List[Conversion] = []

    def guardar(self, conversion: Conversion) -> None:
        self._historial.append(conversion)

    def listar(self) -> List[Conversion]:
        return list(self._historial)

    def limpiar(self) -> None:
        self._historial.clear()