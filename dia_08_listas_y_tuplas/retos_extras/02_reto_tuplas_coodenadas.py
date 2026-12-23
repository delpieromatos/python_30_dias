"""
Objetivo: 
Practicar el acceso por índice, el desempaquetado y la inmutabilidad de las Tuplas.

Requisitos:
1. Crea una tupla llamada `coordenadas` con 3 valores flotantes: `(latitud, longitud, altitud)` (ejemplo: `(-12.04637, -77.04279, 154.5)`).
2. Imprime los valores accediendo individualmente por sus índices (`[0]`, `[1]`, `[2]`).
3. Realiza el desempaquetado de la tupla en tres variables (`lat`, `lon`, `alt = coordenadas`) e imprímelas usando f-strings.
4. Agrega un comentario al final del código explicando qué pasaría si intentas modificar un elemento de la tupla (o intenta hacer `coordenadas[0] = 0` para observar el error).
"""

# Crear tupla 
coordenadas = (-24.03627, - 84.05368, 144.5)

# Imprimir los valores individualmente
print(f"Latitud: {coordenadas[0]}")
print(f"Longitud: {coordenadas[1]}")
print(f"Altitud: {coordenadas[2]}")

# Desempaquetar la tupla
lat, lon, alt = coordenadas

# Imprimir coodenadas
print("Coodenadas desempaquetadas: ")
print(f"Latitud: {lat}")
print(f"Longitud: {lon}")
print(f"Altitud: {alt}")

# Las tuplas son inmutables no podemos modificar sus elementos:
# coordenadas[0] = 0   <- ERROR