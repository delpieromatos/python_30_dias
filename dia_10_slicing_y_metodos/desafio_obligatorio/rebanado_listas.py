"""
Objetivo:
Practicar la extracción de sublistas e inversión 
mediante slicing ([inicio:fin:paso])

Requisitos:
1. Crea una lista llamada numeros con los números 
del 1 al 10 ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
2. Extrae los primeros 5 elementos usando slicing ([:5])
3. Extrae los últimos 3 elementos usando índices slicing ([-3:])
4. Extrae los elementos en posiciones de 2 en 2 ([::2])
5. Crea una versión de la lista invertida usando [::-1]
6. Imprime en pantalla cada uno de los resultados indicando que se extrajo
"""

# Crear lista
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Extraer los primeros 5 números
primeros_cinco = numeros[:5]

# Extraer los 3 últimos números
ultimos_tres = numeros[-3:]

# Extraer elementos en posiciones de 2 en 2
dos_en_dos = numeros[::2]

# Lista invertida con slicing
invertida = numeros[::-1]

# Imprimir resultados
print(f"Lista original: {numeros}")
print(f"Primeros 5 elementos: {primeros_cinco}")
print(f"Últimos tres elementos: {ultimos_tres}")
print(f"De 2 en 2: {dos_en_dos}")
print(f"Lista invertida: {invertida}")