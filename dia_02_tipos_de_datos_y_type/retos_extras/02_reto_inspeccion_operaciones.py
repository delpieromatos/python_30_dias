"""
Enunciado:
Crea libremente al menos 3 expresiones o cálculos combinando distintos tipos primitivos 
(por ejemplo: sumar un int con un float, multiplicar un str por un int, o realizar una comparación). 
Guarda los resultados en variables e imprime cada resultado junto a su clase detectada por type().
"""

# 1. Operación mixta entre entero y flotante
suma_mixta = 12 + 6.5
print(f"12 + 6.5 = {suma_mixta} | Tipo de resultado: {type(suma_mixta)}")

# 2. Operación entre texto y número
num_texto = "Hola " * 4
print(f"Hola * 4 = {num_texto} | Tipo de resultado: {type(num_texto)}" )

# 3. Comparación de valores
comparacion = 15 >= 10
print(f"15 >= 10 es {comparacion} | Tipo de resultado: {type(comparacion)}")
