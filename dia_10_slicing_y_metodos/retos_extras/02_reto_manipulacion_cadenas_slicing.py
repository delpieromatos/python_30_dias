"""
Objetivo:
Aplicar slicing a cadenas de texto (str) e implementar un verificador
básico de palíndromos (palabras que se leen igual al derecho y al revés)

Requisitos:
1. Crea una variable con una palabra en texto (ej. palabra = "Radar")
2. Genera una variable con la palabra invertida usando slicing (palabra [::-1])
3. Compara ambas palabras convertidas a minúsculas con .lower() para
comprobar si es un palíndromo (palabra.lower() == palabra_invertida-lower())
4. Muestra en pantalla la palabra original, la versión invertida y un
mensaje booleano o descriptivo que confirme si es o no un palíndormo.
"""

# Crear variable con una palabra
palabra = "Radar"

# Palabra invertida
palabra_invertida = palabra[::-1]

# Comprobar si es un palíndromo comparando ambas en minúsculas
es_palindromo = palabra.lower() == palabra_invertida.lower()

# Imprimir resultaedos
print(f"Palabra original: {palabra}")
print(f"Palabra invertida: {palabra_invertida}")
print(f"¿Es un palíndromo?: {es_palindromo}")