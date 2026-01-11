"""
Fachada del sistema (Patrón Facade).

El usuario llama a un solo servicio para convertir y guardar historial.
"""

from __future__ import annotations
from typing import Dict

from convertidor_unidades_app.modelos.conversion import Conversion
from convertidor_unidades_app.servicios.estrategias import EstrategiaConversion
from convertidor_unidades_app.servicios.repositorio import HistorialRepositorioMemoria


class ConvertidorFacade:
    """
    Facade: expone una interfaz simple para convertir unidades.
    Internamente usa Strategy + Repository.
    """

    def __init__(
        self,
        estrategias: Dict[str, EstrategiaConversion],
        repositorio: HistorialRepositorioMemoria,
    ) -> None:
        self._estrategias = estrategias
        self._repositorio = repositorio

    def convertir(
        self,
        categoria: str,
        valor: float,
        origen: str,
        destino: str,
    ) -> Conversion:
        categoria = categoria.strip().lower()
        exitoso = True

        try:
            estrategia = self._estrategias[categoria]  # KeyError si no existe
            resultado = estrategia.convertir(valor=valor, origen=origen, destino=destino)
        except Exception:
            exitoso = False
            resultado = 0.0

        conversion = Conversion(
            categoria=categoria,
            unidad_origen=origen,
            unidad_destino=destino,
            valor_entrada=valor,
            valor_salida=resultado,
            exitoso=exitoso,
        )
        self._repositorio.guardar(conversion)
        return conversion

    def ver_historial(self) -> list[Conversion]:
        return self._repositorio.listar()

    def limpiar_historial(self) -> None:
        self._repositorio.limpiar()