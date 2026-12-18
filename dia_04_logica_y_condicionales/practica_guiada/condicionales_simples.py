#=============================================
# DÍA 4: Uso fundamental de estructuras if y else.
# FECHA: 17/12/2026
#=============================================

"""
Objetivo: Evaluar una condición numérica sencilla 
(como la mayoría de edad o la aprobación de una nota) 
para mostrar un mensaje diferido según el resultado booleano.
"""

# 1. Definicíon de variables
edad = 18
limite_edad = 18

# 2. Estructura condicional básica
print("-----CONTROL DE ACCESO-----")
if edad >= limite_edad:
    print(f"Edad detectada: Tiene {edad} años")
    print(f"Acceso concedido: Eres mayor de edad")
else:
    print(f"Edad detectada: Tiene {edad} años")
    print(f"Accedo denegado: Eres menor de edad")

print("-----Evaluación completada-----")