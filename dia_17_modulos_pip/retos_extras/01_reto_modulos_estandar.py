"""
RETO 01
Objetivo:
Practicar el uso de módulos integrados de Python (`math` y `random`) junto con la creación de alias usando `as`.

Requisitos:
1. Importa `math` completo y usa `math.sqrt()` para calcular la raíz cuadrada de un número, y `math.pow()` para elevar un número a una potencia.
2. Importa `pi` desde `math` asignándole un alias con `as` (por ejemplo, `from math import pi as numero_pi`).
3. Importa el módulo `random` y úsalo para generar un número entero aleatorio entre `1` y `10` (con `random.randint(1, 10)`).
4. Imprime todos los resultados en consola.
"""

# Importar math y pi directamente
import math
import random
from math import pi as numero_pi

# Calcualar y guardar
raiz = math.sqrt(81)
potencia = math.pow(2, 5)
aleatorio = random.randint(1, 10)

# Imprimir raiz, potencia y pi
print(f"Raíz cuadrada de 81: {raiz}")
print(f"2 ^ 5 es: {potencia}")
print(f"Valor de pi con alias: {numero_pi:.4f}")

# Imprimir número aleatorio con random
print(f"Número aleatorio entre 1 y 10: {aleatorio}")