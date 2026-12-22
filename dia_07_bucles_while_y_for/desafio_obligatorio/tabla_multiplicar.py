"""
Objetivo: 
Crear un programa que genere la tabla de multiplicar de cualquier número ingresado por el usuario.

Requisitos:
1. Solicita al usuario mediante `input()` qué número quiere multiplicar (conviértelo a `int`).

2. Usa un bucle `for` con `range(1, 11)` para recorrer los multiplicadores del 1 al 10.

3. Imprime en pantalla cada multiplicación formateada con f-strings (ejemplo: `7 x 1 = 7`).
"""

# Pedir y convertir a número entero
numero = int(input("Ingrese el número que quiere multiplicar: "))

# Imprimir tabla de multiplicar con bucle for
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")