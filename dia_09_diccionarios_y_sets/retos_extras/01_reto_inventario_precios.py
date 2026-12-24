"""
Objetivo: Recorrer un diccionario de productos y sus precios 
para calcular el costo total del inventario.

Requisitos:
1. Crea un diccionario llamado `precios` con 4 productos y sus valores 
numéricos (ej. `{"manzana": 1.5, "pan": 2.0, "leche": 3.8, "arroz": 4.2}`).
2. Inicializa una variable acumuladora en `0` (`total = 0`).
3. Usa un bucle `for` iterando sobre los valores (`for precio in precios.values():`) 
o sobre parejas (`for producto, precio in precios.items():`) para sumar cada precio al `total`.
4. Muestra en pantalla el costo total acumulado del inventario.
"""

# Crear diccinario
precios = {
    "gaseosa": 5.0, 
    "pan": 2.0, 
    "arroz": 5.0, 
    "atún": 4.5
    }

# Inciar acumulador
total = 0

# Bucle for (obtiene todos los valores)
for precio in precios.values():
    total += precio

# Imprime el resultado
print(f"El costo total es de: {total}")