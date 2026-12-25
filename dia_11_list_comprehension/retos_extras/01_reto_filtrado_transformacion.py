"""
Objetivo:
Filtrar y transformar textos simultáneamente en una sola línea.

Requisitos:
1. Crea una lista con lenguajes de programación: 
`lenguajes = ["python", "java", "c++", "javascript", "php", "typescript"]`.
2. Crea una lista llamada `lenguajes_largos` usando list comprehension que 
convierta a mayúsculas (`.upper()`) únicamente los lenguajes que tengan más de 4 letras (`len(nombre) > 4).
3. Imprime la lista original y la lista resultante.
"""

# Crear lista
lenguajes = ["Python", "Java", "c++", "Javascript", "c#"]

# Convertir a mayúsculaS mayores de 4 letras
lenguajes_largos = [n.upper() for n in lenguajes if (len(n) > 4)]

# Imprimir resultados
print(f"Lista original: {lenguajes}")
print(f"Lista resuelta: { lenguajes_largos}")