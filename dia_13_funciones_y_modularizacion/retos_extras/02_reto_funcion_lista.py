"""
Objetivo:
Procesar una colección (lista) dentro de una función y retornar un valor numérico calculado.

Requisitos:
1. Crea una función llamada `obtener_promedio(numeros)` que reciba una lista de números.
2. Dentro de la función, calcula el promedio dividiendo la suma total entre la cantidad 
de elementos (`sum(numeros) / len(numeros)`). (Tip: si la lista está vacía, retorna 0 para evitar errores de división por cero).
3. Llama a la función pasándole una lista de calificaciones y muestra el promedio redondeado a 2 decimales.
"""

# Crear función 'def' e 'if'
def obtener_promedio(numeros):
    if not numeros:
        return 0
    
    promedio = sum(numeros) / len(numeros)
    return promedio

# Guardar valores
calificaciones = [15, 20, 18, 11, 14, 12, 19]
promedio = obtener_promedio(calificaciones)

# Imprimir resultados
print(f"Calificaciones: {calificaciones}")
print(f"Promedio general: {promedio:.2f}")