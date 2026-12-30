"""
Objetivo:
Utilizar el prefijo * para aceptar un número arbitrario de argumentos separados por comas y recorrerlos con un bucle `for`.

Requisitos:
1. Define una función llamada `sumar_todos(*numeros)` que acepte cualquier cantidad de números.
2. Recorre `numeros` con un bucle `for` para acumular la suma total y retórnala.
3. Prueba la función llamándola primero con 2 números y luego con 5 números, e imprime ambos totales.
"""

# Definir función 'def' y for'
def sumar_todos(*numeros):
    suma = 0          # Acumulador
    for i in numeros:
        suma += i
    return suma

# LLamar a la función y guardar los resultados
caso_1 = sumar_todos(4, 5)
caso_2 = sumar_todos(3, 1, 4, 2, 8)

# Imprimir ambos totales
print(f"Primer caso: {caso_1}")
print(f"Segundo caso: {caso_2}")