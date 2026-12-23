"""
Objetivo: 
Analizar una lista de notas/calificaciones numéricas 
usando funciones integradas de Python.

Requisitos:
1. Crea una lista de calificaciones (ej. `[15.5, 18.0, 12.0, 20.0, 9.5]`).
2. Calcula la suma total con `sum()`, la nota máxima con `max()` y la nota mínima con `min()`.
3. Calcula el promedio general dividiendo `sum(notas) / len(notas)`.
4. Muestra un resumen claro formateado con f-strings (con 2 decimales para el promedio).
"""

# Crear lista de notas
notas = [13.5, 16.0, 18.5, 11.5, 9.0]

# Calcular suma total, nota máxima, nota mínima y promedio
suma_total = sum(notas)
nota_max = max(notas)
nota_min = min(notas)

promedio = suma_total / len(notas)

# Imprimir resultados
print(f"Suma total de notas: {suma_total}")
print(f"Nota máxima: {nota_max}")
print(f"Nota mínima: {nota_min}")
print(f"Promedio general: {promedio:.2f}")