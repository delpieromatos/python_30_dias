#===========================================
# DÍA 17: Módulos y gestor pip
# Archivo: modulos_pip.py
# FECHA: 01/01/2027
#===========================================

import mi_modulo
from mi_modulo import saludar_curso
import math
from math import pi as valor_pi


# 1. Usar módulo propia importado completo
resultado = mi_modulo.sumar(12, 8)
print(f"Suma desde mi_modulo: {resultado}")


# 2. Usar función importada directamente con 'from... import...'
saludar_curso("Miguel")


# 3. Usar módulo estándar 'math' completo y con alias 'as'
print(f"Valor de pi (desde math): {math.pi}")
print(f"Valor de pi (con alias): {valor_pi}")
print(f"Potencia 2^8 con math.pow: {math.pow(2, 8)}")
print(f"Raíz cuadrada con 81 con math.sqrt: {math.sqrt(81)}")

# Comandos útiles
print("Comandos útiles de pip para probar en la terminal:")
print("pip --version")
print("pip list")