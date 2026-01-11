"""
Aplicación: Convertidor de Unidades con historial (POO).

Cumple el deber:
- Tarea sencilla: convertir unidades (temperatura/longitud)
- Tipos: int, float, str, bool
- Identificadores snake_case
- Comentarios + docstrings
- Modularidad + patrón Strategy/Facade + repositorio en memoria
"""

from __future__ import annotations

from convertidor_unidades_app.servicios.estrategias import EstrategiaLongitud, EstrategiaTemperatura
from convertidor_unidades_app.servicios.repositorio import HistorialRepositorioMemoria
from convertidor_unidades_app.servicios.convertidor import ConvertidorFacade


def solicitar_flotante(mensaje: str) -> float:
    """Solicita un float al usuario (acepta negativos si el caso lo permite)."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: ingrese un número válido (float).")


def mostrar_menu() -> int:
    """Muestra el menú y retorna la opción (int)."""
    print("\n==== CONVERTIDOR DE UNIDADES ====")
    print("1. Convertir Temperatura (C, F, K)")
    print("2. Convertir Longitud (m, km, mi)")
    print("3. Ver historial")
    print("4. Limpiar historial")
    print("5. Salir")

    while True:
        try:
            opcion = int(input("Seleccione una opción (1-5): "))
            if 1 <= opcion <= 5:
                return opcion
            print("Opción inválida. Intente de nuevo.")
        except ValueError:
            print("Error: ingrese un número entero (int).")


def main() -> None:
    # Configuración de la app (Facade + Strategy + Repository)
    repositorio = HistorialRepositorioMemoria()
    estrategias = {
        "temperatura": EstrategiaTemperatura(),
        "longitud": EstrategiaLongitud(),
    }
    app = ConvertidorFacade(estrategias=estrategias, repositorio=repositorio)

    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            categoria = "temperatura"
            valor = solicitar_flotante("Valor a convertir: ")
            origen = input("Unidad origen (C/F/K): ").strip()
            destino = input("Unidad destino (C/F/K): ").strip()

            conversion = app.convertir(categoria=categoria, valor=valor, origen=origen, destino=destino)
            if conversion.exitoso:
                print(f"Resultado: {conversion.valor_entrada} {conversion.unidad_origen} = {conversion.valor_salida:.2f} {conversion.unidad_destino}")
            else:
                print("Error: conversión no válida. Revise unidades y vuelva a intentar.")

        elif opcion == 2:
            categoria = "longitud"
            valor = solicitar_flotante("Valor a convertir: ")
            origen = input("Unidad origen (m/km/mi): ").strip()
            destino = input("Unidad destino (m/km/mi): ").strip()

            conversion = app.convertir(categoria=categoria, valor=valor, origen=origen, destino=destino)
            if conversion.exitoso:
                print(f"Resultado: {conversion.valor_entrada} {conversion.unidad_origen} = {conversion.valor_salida:.4f} {conversion.unidad_destino}")
            else:
                print("Error: conversión no válida. Revise unidades y vuelva a intentar.")

        elif opcion == 3:
            historial = app.ver_historial()
            if not historial:
                print("Historial vacío.")
            else:
                print("\n--- HISTORIAL ---")
                for i, c in enumerate(historial, start=1):  # i = int
                    estado = "OK" if c.exitoso else "ERROR"  # bool -> str
                    print(f"{i}. [{estado}] {c.categoria}: {c.valor_entrada} {c.unidad_origen} -> {c.valor_salida:.4f} {c.unidad_destino}")
                print("---------------")

        elif opcion == 4:
            app.limpiar_historial()
            print("Historial limpiado.")

        elif opcion == 5:
            print("¡Hasta luego!")
            break


if __name__ == "__main__":
    main()