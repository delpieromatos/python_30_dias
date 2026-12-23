#===============================
# DÍA 8: Aprender a almacenar y manipular datos usando listas y tuplas, 
# aplicando funciones de cálculo y desempaquetado.
# FECHA: 22/12/2026
#===============================

"""
Objetivo:
Explorar la mutabilidad de listas y la inmutabilidad de tuplas.
"""

# 1. LISTAS (Mutables - se pueden cambiar)
lenguajes = ["Python", "Java", "C++"]
print(f"Lenguajes de programación: {lenguajes}")

# Agregar elementos con (.append)
lenguajes.append("JavaScript")
print(f"Después de .append('JavaScript'): {lenguajes}")

# Modificar un elemento mediante su índice
lenguajes[1] = "C#"
print(f"Después de modificiar el índice 1: {lenguajes}")

# Eliminar un elemento con (.remove)
lenguajes.remove("C++")
print(f"Después de .remove('C++'): {lenguajes}")

# Consultar tamaño de la lista
print(f"Cantidad total de elementos: {len(lenguajes)}")


# 2. TUPLAS (Inmutables - no se pueden cambiar)
coordenadas = (10.5, -73.4, 5.0)
print(f"Tupla de coordenadas: {coordenadas}")

# Acceso por índice (Indexing)
print(f"Latitud (índice 0): {coordenadas[0]}")
print(f"Longitud (índice 1): {coordenadas[1]}")