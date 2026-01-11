"""
Modelo de Conversión.

Demuestra tipos de datos:
- str (categoria, origen, destino)
- float (valor_entrada, valor_salida)
- bool (exitoso)
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Conversion:
    """Representa un registro de conversión realizado por el usuario."""
    categoria: str
    unidad_origen: str
    unidad_destino: str
    valor_entrada: float
    valor_salida: float
    exitoso: bool