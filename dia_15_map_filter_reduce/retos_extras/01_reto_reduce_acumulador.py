"""
Objetivo:
Importar `reduce` desde `functools` y combinarlo con una `lambda` 
para consolidar toda una lista en un solo valor.

Requisitos:
1. Importa `reduce` con `from functools import reduce`.
2. Crea una lista de números (por ejemplo: `[2, 3, 4, 5]`).
3. Usa `reduce()` y una `lambda` con dos parámetros (`acumulado, actual`) 
para calcular el producto total (multiplicar todos los números entre sí).
4. Imprime la lista original y el resultado final.
"""

# Importar reduce()
from functools import reduce

# Crear lista de números
numeros = [1, 2, 3, 4, 5, 6]

# Aplicar reduce() y lambda
total = reduce(lambda x, y: x * y, numeros)

# Imprimir resultados
print(f"Lista original: {numeros}")
print(f"Resultado total: {total}")