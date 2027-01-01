"""
Objetivo:
Practicar la estructura completa `try - except - else - finally` 
capturando excepciones específicas (`ValueError` y `ZeroDivisionError`).

Requisitos:
1. Define una función llamada `dividir_seguro(a, b)`.
2. Dentro del `try`, convierte `a` y `b` a `float` (o `int`) y calcula `a / b`.
3. Captura `ValueError` si alguno de los valores no se puede convertir a 
número, y `ZeroDivisionError` si el divisor es cero.
4. Usa `else` para imprimir el resultado de la división cuando no ocurra ningún 
error, y `finally` para imprimir un mensaje indicando que la operación finalizó.
5. Prueba la función con tres casos: una división válida, una división 
entre cero y un texto no numérico.
"""

# Definir función
def dividir_seguro(a, b):
    print("-" * 32)
    try:
        # Convertir a float
        a = float(a)
        b = float(b)
        division = a / b
    # Capturar ValueError
    except ValueError:
        print("No se puede convertir a número.")
    # Capturar ZeroDivisionError
    except ZeroDivisionError:
        print("El divisor es cero.")
    else:
        print(f"División exitosa: {division}")
    # Aplicar finally
    finally:
        print("La operación finalizó.")

# Pruebas
dividir_seguro(40, 2)
dividir_seguro(20, 0)
dividir_seguro("Zero", 8)
print("-" * 32)