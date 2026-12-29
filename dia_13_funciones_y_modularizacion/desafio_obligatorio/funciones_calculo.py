"""
Objetivo:
Crear funciones con parámetros que devuelvan resultados 
reutilizables mediante `return`.

Requisitos:
1. Define una función llamada `calcular_area_rectangulo(base, altura)` 
que retorne el resultado de `base * altura`.
2. Define una función llamada `es_mayor_de_edad(edad)` que 
retorne `True` si `edad >= 18`, o `False` en caso contrario.
3. Llama a ambas funciones, guarda sus valores en variables e 
imprime los resultados en consola.
"""

# Crear función 'def', calcular área de un rectángulo
def calcular_area_rectangulo(base, altura):
    resultado = base * altura
    return resultado

# Crear 'def' es mayor de edad
def es_mayor_de_edad(edad):
    if edad >= 18:
        return True
    else:
        return False

# Guardar valores
area_rectangulo = calcular_area_rectangulo(3, 7)
mayor_edad = es_mayor_de_edad(20)

# Imprimir resultados
print(f"Área de un rectángulo: {area_rectangulo}")
print(f"¿Es mayor de edad?: {mayor_edad}")