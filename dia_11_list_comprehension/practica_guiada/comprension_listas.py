#========================================
# DÍA 11: Comprensión de listas (List Comprehension)
# FECHA: 25/12/2026
#========================================

# 1. Comparación: Bucle tradicinal vs List Comprehension
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Forma tradicional (3 líneas)
cuadrados_tradicional = []
for n in numeros:
    cuadrados_tradicional.append(n ** 2)

# Con List Comprehension (1 línea)
cuadrados = [n ** 2 for n in numeros]

print(f"Lista original: {numeros}")
print(f"Cuadrados: {cuadrados}")


# 2. Filtrado con condición 'if'
# Extrer solo los números pares
pares = [n for n in numeros if n % 2 == 0]
print(f"Números pares: {pares}")


# 3. Transformación de cadaenas de texto
nombres = ["ana", "carlos", "beatriz", "david"]
nombres_mayus = [nombre.capitalize() for nombre in nombres]

print(f"Nombres originales: {nombres}")
print(f"Nombres formateados: {nombres_mayus}")