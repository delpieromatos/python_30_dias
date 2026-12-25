#========================================
# DÍA 10: Métodos avanzados y slicing
# FECHA: 24/12/2026
#========================================

# 1. SLICING (Rebanado de Listas)
numeros = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]
print(f"Lista completa: {numeros}")

# Extraer sublista del índice 2 al 5 (el 5 no se incluye -> índices 2, 3, 4)
sublista = numeros[2:5]
print(f"Slicing [2:5]: {sublista}")

# Extraer los primeros 4 elementos y los últimos 3
primeros_cuatro = numeros[:4]
ultimos_tres = numeros[-3:]
print(f"Primeros 4 [:4]: {primeros_cuatro}")
print(f"Últimos 3 [-3:]: {ultimos_tres}")

# Invertir la lista completa con slicing [::-1]
lista_invertida = numeros[::-1]
print(f"Lista invertida [::-1]: {lista_invertida}")


# 2. MÉTODOS AVANZADOS DE LISTAS
desordenados = [45, 12, 89, 3, 27, 12, 64]
print(f"Lista desordenada: {desordenados}")

# Ordenar usando sorted() (devuelve nueva lista)
ordenada_nueva = sorted(desordenados)
print(f"Con sorted(): {ordenada_nueva} ")
print(f"Original sigue igual: {desordenados}")

# Contar apariciones y buscar índice
print(f"El número 12 se repite: {desordenados.count(12)} veces")
print(f"El número 89 está en el índice: {desordenados.index(89)}")

# Ordenar in-place con .sort() (modifica la lista original)
desordenados.sort()
print(f"Después de .sort(): {desordenados}")