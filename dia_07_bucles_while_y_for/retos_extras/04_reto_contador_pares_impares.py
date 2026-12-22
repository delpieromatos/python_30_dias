"""
Objetivo: 
Clasificar una serie de números ingresados por el usuario y 
contar cuántos son pares y cuántos impares.

Requisitos:
1. Pregunta al usuario cuántos números desea evaluar en total 
(ej. `total_numeros = int(input(...))`).

2. Inicializa dos contadores en `0` (`pares = 0` e `impares = 0`).

3. Usa un bucle `for` que se repita esa cantidad de veces.

4. En cada iteración, solicita un número entero al usuario.

5. Evalúa con un `if-else` usando el operador módulo (`num % 2 == 0`) 
si es par o impar e incrementa el contador correspondiente.

6. Al terminar el bucle, muestra un resumen con la cantidad final 
de números pares e impares.
"""

# Pedir al usuario la cantidad a evaluar
total_numeros = int(input("Ingrese cuantos números quiere evaluar: "))

# Iniciar contadores
pares = 0
impares = 0

# Bucle for, range(), input(), if-else
for i in range(1, total_numeros + 1):
    numero = int(input(f"Ingrese un número [{i}/{total_numeros}]: "))
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

# Imprimir resultado de contadores
print(f"Cantidad de números pares: {pares}")
print(f"Cantidad de números impares: {impares}")