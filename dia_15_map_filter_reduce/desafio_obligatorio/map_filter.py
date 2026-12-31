"""
Objetivo:
Usar funciones `lambda` junto con `map()` y `filter()` para 
transformar y filtrar una lista de datos en pocas líneas.

Requisitos:
1. Crea una lista de precios (por ejemplo: `[10, 25, 50, 80, 120]`).
2. Usa `map()` con una `lambda` para generar una nueva lista aplicando 
un 10% de descuento a cada precio (`p * 0.90`).
3. Usa `filter()` con una `lambda` sobre la lista original para 
quedarte únicamente con los precios mayores o iguales a 50.
4. Convierte ambos resultados con `list()` e imprímelos en consola.
"""
# Crear lista de precios
precios = [35, 10, 20, 60, 50, 120]

# Aplicar map() y lambda
descuento = list(map(lambda p: p * 0.90, precios))

# Aplicar filter() y lambda
mayores_50 = list(filter(lambda p: p >= 50, precios))

# Imprimir resultados
print(f"Precios originales: {precios}")
print(f"Descuento del 10%: {descuento}")
print(f"Precios mayores o iguales a S/50: {mayores_50}")