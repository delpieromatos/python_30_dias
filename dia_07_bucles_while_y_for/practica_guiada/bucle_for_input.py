#=================================================
# DÍA 7: Bucle for e input()
# FECHA: 21/12/2026
#=================================================

"""
Objetivo: 
Saludo personalizado repetido N veces según la entrada del usuario.
"""

# 1. Entrada de datos por consola
# input() recibe texto; int() lo convierte a entero
nombre = input("Ingrese su nombre: ")
total_saludos = int(input("¿Cuántas veces quieres saludar?: "))

print("-" * 36)

# 2. Iteración con bucle for y range()
# Range(1, total_saludos + 1) genera la secuencia desde 1 hasta total saludos
for i in range(1, total_saludos + 1):
    print(f"[{i}/{total_saludos}] ¡Hola, {nombre}! Bienvenido/a.")