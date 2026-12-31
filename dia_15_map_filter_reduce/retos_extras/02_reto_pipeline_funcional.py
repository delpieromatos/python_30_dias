"""
Objetivo:
Encadenar `filter()`, `map()` y `reduce()` sobre una lista de 
texto para construir un pequeño flujo de procesamiento funcional.

Requisitos:
1. Crea una lista de palabras (por ejemplo: 
`["ana", "python", "sol", "codigo", "luz", "datos"]`).
2. Usa `filter()` + `lambda` para quedarte solo con las palabras 
que tengan más de 4 letras (`len(p) > 4`).
3. Usa `map()` + `lambda` para transformar esas palabras 
filtradas a MAYÚSCULAS (`.upper()`).
4. Usa `reduce()` + `lambda` para unir las palabras en un 
solo texto separado por `" | "`.
5. Imprime cada paso y el resultado final.
"""

# Importar reduce()
from functools import reduce

# Crear lista 'palabras'
palabras = ["Python", "Luna", "Lenguajes", "Código", "Sol"]

# Usar filter() y lambda
mayores_cuatro_letras = list(filter(lambda p: len(p) > 4, palabras))

# Usar map() y lambda
convertir_mayusculas = list(map(lambda x: x.upper(), mayores_cuatro_letras))

# Usar reduce() y lambda
unidas = reduce(lambda x, a: x + " | " + a, convertir_mayusculas)

# Imprimir resultados
print(f"Lista original: {palabras}")
print(f"Palabras con más de 4 letras: {mayores_cuatro_letras}")
print(f"Palabras a mayúsculas: {convertir_mayusculas}")
print(f"Palabras unidas: {unidas}")