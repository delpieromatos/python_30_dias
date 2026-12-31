#========================================
# DÍA 15: Lambdas y map / filter / reduce
# FECHA: 30/12/2026
#========================================

from functools import reduce

# 1. Función lambda asiganada a una variable
sumar = lambda a, b: a + b
print(f"Lambda directa (10 + 5): {sumar(10, 5)}")

numeros = [20 - 24]
print(f"Lista original: {numeros}")

# 2. map(): Transformar cada elemento (multiplicar por 2)
duplicados = list(map(lambda n: n * 2, numeros))
print(f"Con map (2x): {duplicados}")

# 3. filter(): Conservar solo los elementos que cumplen una condición (> 10)
mayores_a_diez = list(filter(lambda n: n > 10, numeros))
print(f"Con filter (> 10): {mayores_a_diez}")

# 4. Reduce(): Acumular todos los elementos en un único resultado (suma total)
suma_total = reduce(lambda acumulado, actual: acumulado + actual, numeros)
print(f"Con reduce (suma total): {suma_total}")