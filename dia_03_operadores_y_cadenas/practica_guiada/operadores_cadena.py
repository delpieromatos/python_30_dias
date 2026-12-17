#=============================================
# DÍA 3: Operadores aritméticos, relacionales y manejo de cadenas.
# FECHA: 16/12/2026
#=============================================

"""
Objetivo:
Demostrar el uso de operadores matemáticos básicos, 
concatenación y repetición de texto, así como comparaciones elementales entre valores.
"""

# 1. Operadores aritméticos
a = 15
b = 4

print("--- 1. OPERACIONES ARITMÉTICAS ---")
print(f"Suma {a} + {b}:", a + b)
print(f"Resta {a} - {b}:", a - b)
print(f"Multiplicación {a} * {b}:", a * b)
print(f"División flotante {a} / {b}:", a / b)
print(f"División entera {a} // {b}:", a // b)
print(f"Módulo {a} % {b}:", a % b)
print(f"Potencia {a} ** {b}:", a ** b)

# 2. Manejo de cadenas (Concatenación, repetición y len)
saludo = "Hola "
curso = "Python"

print("--- 2. OPERACIONES CON CADENAS ---")
mensaje_unido = saludo + curso + "!"
print("Concatenación: ", mensaje_unido)
print("Repetición de texto: ", saludo * 3)
print("Longitud del mensaje: ", len(mensaje_unido))

# 3. Operadores de comparación
print("--- 3. COMPARACIONES RELACIONALES")
print(f"¿{a} es mayor que {b}?: ", a > b)
print(f"¿{a} es igual a {b}?: ", a == b)