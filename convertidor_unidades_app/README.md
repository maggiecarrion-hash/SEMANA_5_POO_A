# Convertidor de Unidades (POO) - Tipos de datos e Identificadores

## Descripción (tarea sencilla)
Aplicación que convierte unidades de **temperatura** (C/F/K) y **longitud** (m/km/mi) y guarda un **historial en memoria**.

## Tipos de datos usados
- `int`: opciones del menú, contador del historial
- `float`: valores a convertir, resultados
- `str`: unidades, categoría, mensajes
- `bool`: campo `exitoso` para indicar si la conversión fue válida

## Identificadores (snake_case)
Variables y funciones: `mostrar_menu`, `solicitar_flotante`, `limpiar_historial`, etc.

## Modularidad (como el ejemplo del docente)
- `modelos/`: estructura `Conversion`
- `servicios/`: estrategias, repositorio y fachada
- `main.py`: ejecución y menú

## Patrones de diseño
- **Strategy**: `EstrategiaConversion` + estrategias concretas (Temperatura/Longitud)
- **Facade**: `ConvertidorFacade` para usar el sistema con una sola interfaz
- **Repository (en memoria)**: `HistorialRepositorioMemoria`

## Pilares de la POO
- **Abstracción**: `EstrategiaConversion` define el comportamiento general
- **Herencia**: estrategias concretas heredan de la clase base
- **Polimorfismo**: `convertir()` cambia según la estrategia seleccionada
- **Encapsulación**: el historial se gestiona dentro del repositorio

## Ejecución
```bash
python -m convertidor_unidades_app.main