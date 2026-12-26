"""
DÍA 12:
Objetivo del Proyecto 2: Sistema de Gestión e Inspección de Inventario

Construir un script interactivo en Python que simule el control 
de inventario y análisis de ventas de una tienda.

Requisitos del Proyecto:

1. Tuplas: Definir la información inmutable de la tienda (ejemplo: `TIENDA_INFO = (101, "TechStore Central", "v1.0")`).
2. Diccionarios: Almacenar el catálogo principal donde cada producto tenga `precio`, `stock` y `categoría`.
3. Conjuntos (sets): Obtener automáticamente la lista de categorías únicas sin duplicados.
4. Listas: Mantener un historial de ventas realizadas.
5. List Comprehensions:
  * Filtrar productos con stock crítico (menos de 5 unidades).
  * Generar una lista con los precios que incluyen IVA (19% o 21%).
"""

# Crear tupla
tienda_info = (101, "TechStore Central", "v1.0")

print(f"Tienda: {tienda_info[1]}")
print(f"Código: {tienda_info[0]}")
print(f"Versión: {tienda_info[2]}")

# Crear diccionario con catálogo de productos
inventario = {
    "Audífonos": {"precio": 45, "stock": 8, "categoría": "Electrónica"},
    "Mouse":{"precio": 35, "stock": 15, "categoría": "Accesorios"},  
    "Teclado": {"precio": 120, "stock": 10, "categoría": "Accesorios"},
    "Cargador": {"precio": 30, "stock": 20,"categoría": "Accesorios"},
    "Monitor": {"precio": 250, "stock": 4, "categoría": "Electrónica"}   
}

# Obtener categorías únicas
categorias_unicas = {info["categoría"] for info in inventario.values()}
print(f"Categorías registradas (únicas): {categorias_unicas} ")

# Filtrar productos con menos de 5 unidades
stock_critico = [prod for prod, info in inventario.items() if info["stock"] < 5]
print(f"Alerta de reabastecimiento (stock < 5): {stock_critico}")

# Calcular precios con IVA (21%)
precios_iva = [round(info["precio"] * 1.21, 2) for info in inventario.values()]
print(f"Precios con IVA (21%): {precios_iva}")

# Registrar ventas
historial_ventas = ["Audífonos", "Monitor", "Mouse", "Mouse"]
total_recaudado = sum(inventario[prod]["precio"] for prod in historial_ventas)
print(f"Historial de ventas del día: {historial_ventas}")
print(f"Total de bruto recaudado: S/{total_recaudado:.2f}")