"""
Objetivo:
Practicar la transformación y el filtrado básico de 
listas usando List Comprehension.

Requisitos:
1. Crea una lista con los números del 1 al 10 
(`numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`).
2. Crea una lista llamada `triplicados` que multiplique cada 
número por 3 usando list comprehension.
3. Crea una lista llamada `mayores_cinco` que contenga solo los números 
mayores a 5 de la lista original usando list comprehension con `if`.
4. Imprime la lista original y las dos nuevas listas.
"""

# Crear lista
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# List comprehension multiplicando por 3
triplicados = [n * 3 for n in numeros]

# List comprehension mayor a 5
mayores_cinco = [n for n in numeros if n > 5]

# Imprimir resultados
print(f"Lista original: {numeros}")
print(f"Lista triplicado: {triplicados}")
print(f"Lista mayor a 5: {mayores_cinco}")