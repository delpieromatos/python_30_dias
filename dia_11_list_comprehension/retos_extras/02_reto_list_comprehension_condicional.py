"""
Objetivo:
Usar expresiones condicionales complejas (`if-else`) 
dentro de una List Comprehension.

Requisitos:
1. Crea una lista con calificaciones de estudiantes: 
`notas = [45, 78, 90, 52, 60, 35, 88]`.
2. Crea una lista llamada `resultados` que reemplace cada nota por la 
palabra `"Aprobado"` si es mayor o igual a 60, o `"Reprobado"` si es menor a 60.
3. Imprime las notas originales y la lista de resultados.
"""

# Crear lista
notas = [34, 65, 68, 43, 60, 76, 28]

# Reemplazar notas a aprobado o desaprobado
resultados = ["Aprobado" if nota >= 60 else "Reprobado" for nota in notas]

# Imprimir resultados
print(f"Lista original: {notas}")
print(f"Lista de resultados: {resultados}")