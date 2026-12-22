"""
Objetivo: 
Calcular la suma acumulada de todos los números 
enteros desde el 1 hasta un número límite N que ingrese el usuario.

Requisitos:
1. Pide al usuario el número límite N con input() (conviértelo a entero).

2. Crea una variable acumuladora inicializada en `0` (ej. `suma_total = 0`).

3. Usa un bucle `for` para sumar cada número del rango.

4. Al finalizar el bucle, muestra en consola el total acumulado (por ejemplo, 
si el usuario ingresa `5`, debe sumar `1 + 2 + 3 + 4 + 5` y mostrar `15`).

"""
# Pedir al usuario el número limite
numero_limite = int(input("Ingrese el número limite: "))

# Inicializa el acumulador en 0
suma_total = 0

# Bucle for con range()
for i in range(1, numero_limite + 1):
    suma_total += i

# Imprimir resultado final acumulado
print(f"La suma total acumulada de 1 hasta {numero_limite} es: {suma_total}")