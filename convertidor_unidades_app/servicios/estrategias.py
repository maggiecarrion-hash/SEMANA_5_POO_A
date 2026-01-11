"""
Estrategias de conversión (Patrón Strategy).

POO:
- Abstracción: clase base abstracta.
- Herencia: estrategias concretas heredan de la base.
- Polimorfismo: todas implementan convertir().
"""

from __future__ import annotations
from abc import ABC, abstractmethod


class EstrategiaConversion(ABC):
    """Interfaz/abstracción para una estrategia de conversión."""

    @property
    @abstractmethod
    def categoria(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def convertir(self, valor: float, origen: str, destino: str) -> float:
        """Convierte un valor desde una unidad origen a una unidad destino."""
        raise NotImplementedError


class EstrategiaTemperatura(EstrategiaConversion):
    """Convierte entre C, F, K."""

    @property
    def categoria(self) -> str:
        return "temperatura"

    def convertir(self, valor: float, origen: str, destino: str) -> float:
        origen = origen.upper()
        destino = destino.upper()

        # Convertir origen -> Celsius
        if origen == "C":
            c = valor
        elif origen == "F":
            c = (valor - 32) * 5 / 9
        elif origen == "K":
            c = valor - 273.15
        else:
            raise ValueError("Unidad de origen inválida (use C, F, K).")

        # Convertir Celsius -> destino
        if destino == "C":
            return c
        if destino == "F":
            return (c * 9 / 5) + 32
        if destino == "K":
            return c + 273.15
        raise ValueError("Unidad de destino inválida (use C, F, K).")


class EstrategiaLongitud(EstrategiaConversion):
    """Convierte entre m, km, mi (millas)."""

    @property
    def categoria(self) -> str:
        return "longitud"

    def convertir(self, valor: float, origen: str, destino: str) -> float:
        origen = origen.lower()
        destino = destino.lower()

        # Pasar origen -> metros
        if origen == "m":
            metros = valor
        elif origen == "km":
            metros = valor * 1000
        elif origen == "mi":
            metros = valor * 1609.344
        else:
            raise ValueError("Unidad de origen inválida (use m, km, mi).")

        # Pasar metros -> destino
        if destino == "m":
            return metros
        if destino == "km":
            return metros / 1000
        if destino == "mi":
            return metros / 1609.344
        raise ValueError("Unidad de destino inválida (use m, km, mi).")