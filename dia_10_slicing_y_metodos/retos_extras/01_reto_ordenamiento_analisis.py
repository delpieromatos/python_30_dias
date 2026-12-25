"""
Objetivo:
Trabajar con métodos de ordenamiento (sorted() vs .sort()),
conteo (.count()) y búsqueda de índices (.index())

Requisitos:
1. Crea una lista de puntajes desordenados con algunos 
valores repetidos (ej. puntajes = [45, 12, 89, 12, 55, 90, 12, 67])
2. Muestra una vista ordenada de menor a mayor sin modificar la lista
original usando sorted()
3. Cuenta cuántas veces se repite el número 12 en la lista usando .count()
4. Obtén el índice de la primera aparición del número 90 usando .index()
5. Ordena la lista original de forma permanente en orden descendente
(de mayor a menor) usando .sort(reverse = True)
6. Imprime todos los resultados de forma ordenada.
"""
# Crear lista
puntajes = [45, 23, 53, 12, 65, 85, 12, 14]

# Vista ordenada de menor a mayor
vista_ordenada = sorted(puntajes)

# Contar cuántas veces se repite un número
cantidad_doce = puntajes.count(12)

# Obtener el índice 
indice_noventa = puntajes.index(85)

# Ordenar la lista original de mayor a menor
puntajes.sort(reverse = True)

# Imprimir resultados
print(f"Lista desordenada original: {[45, 23, 53, 12, 65, 85, 12, 14]}")
print(f"Vista ordenada: {vista_ordenada}")
print(f"El número 12 se repite: {cantidad_doce}")
print(f"El número 85 está en el índice: {indice_noventa}")
print(f"Lista original ordenada de mayor a menor: {puntajes}")