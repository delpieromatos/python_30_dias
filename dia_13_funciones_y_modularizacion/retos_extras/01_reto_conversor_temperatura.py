"""
Objetivo:
Encapsular una fórmula matemática en una función para 
reutilizarla con distintos valores sin duplicar código.

Requisitos:
1. Crea una función llamada `celsius_a_fahrenheit(celsius)` que reciba 
una temperatura en grados Celsius y retorne su equivalente en Fahrenheit 
usando la fórmula `(celsius * 9 / 5) + 32`.
2. Prueba la función con al menos dos temperaturas distintas, guarda 
cada resultado en una variable e imprímelos con un mensaje claro.
"""

# Crear función 'def'
def celsius_a_fahrenheit(celsius):
    convertir = (celsius * 9 / 5) + 32
    return convertir

# Temperatura 'celsius' de entrada
celsius_1 = 24
celsius_2 = 36

# Realizar conversiones
temperatura_1 = celsius_a_fahrenheit(celsius_1)
temperatura_2 = celsius_a_fahrenheit(celsius_2)

# Imprimir resultados
print(f"{celsius_1} °C equivalen a {temperatura_1} °F")
print(f"{celsius_2} °C equivalen a {temperatura_2} °F")