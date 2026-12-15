#=============================================
# DÍA 2: Tipos de datos esenciales y type()
# FECHA: 15/12/2026
#=============================================

"""
Objetivo:
Crear una variable para cada uno de los 4 tipos de datos primitivos(int, float, str, bool) 
y mostrar por pantalla tanto su valor como su tipo de dato exacto usando la función type().
"""

# 1. Definición de variables de los 4 tipos de datos primitivos
edad = 22              # Número entero (int)
estatura = 1.75        # Número decimal (float)
nombre = "Piero"       # Cadena de texto (str)
es_adulto = True       # Valor lógico / booleano (bool)

# 2. Impresión de resultados usando f-strings y type()
print("---DIAGNÓSTICO DE TIPOS PRIMITIVOS")
print(f"Variable 'nombre': {nombre}     | Tipo: {type(nombre)}")
print(f"Variable 'edad': {edad} años     | Tipo: {type(edad)}")
print(f"Variable 'estatura': {estatura} cm | Tipo: {type(estatura)}")
print(f"Varibale 'es_adulto': {es_adulto}   | Tipo: {type(es_adulto)}")
