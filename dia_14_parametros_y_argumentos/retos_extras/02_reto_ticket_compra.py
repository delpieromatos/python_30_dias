"""
Objetivo:
Combinar un parámetro posicional obligatorio, `*args` y un 
parámetro por defecto con palabra clave en una misma función.

Requisitos:
1. Define una función llamada `calcular_ticket(cliente, *precios, descuento=0)`.
2. Suma todos los precios recibidos, aplica el porcentaje de `descuento` 
(`total * (1 - descuento / 100)`) y retorna el monto final.
3. Haz dos pruebas: una sin enviar `descuento` (toma `0` por defecto) y otra 
enviando `descuento=10` por palabra clave.
""" 

# Definir una función 'def'
def calcular_ticket(cliente, *precios, descuento=0):
    total = 0          # Acumulador
    for i in precios:
        total += i
    monto_final = (total * (1 - descuento / 100))
    return f"Cliente: {cliente} | Total: S/{monto_final:.2f}"

# Guardar valores
prueba_1 = calcular_ticket("Luis", 3, 5, 1, 2, 7, 9)
prueba_2 = calcular_ticket("Jorge", 3, 1, 6, 7, 8, descuento=10)

# Imprimir resultados
print(prueba_1)
print(prueba_2)