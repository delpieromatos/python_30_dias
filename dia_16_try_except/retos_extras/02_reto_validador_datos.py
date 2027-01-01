"""
Objetivo:
Combinar un bucle `for` con excepciones específicas y una captura genérica 
`Exception as error` para procesar una lista con datos mixtos sin que el programa colapse.

Requisitos:
1. Crea una lista con datos mezclados, por ejemplo: `datos = ["10", "25", "hola", None, "5", "0"]`.
2. Crea una lista vacía `resultados_validos = []`.
3. Recorre `datos` con un `for` e intenta convertir cada elemento a `int` y dividir 
`100` entre ese valor dentro de un bloque `try`.
4. Captura `ValueError`, `ZeroDivisionError` y añade un `except Exception as error:` 
para cualquier otro fallo inesperado (como `None` generando un `TypeError`).
5. En el bloque `else`, agrega el resultado a `resultados_validos`. Al final del 
script, imprime la lista de resultados exitosos.
"""

# Crear lista
datos = ["10", "Python", None, "25", "0"]

# Crear lista vacía
resultados_validos = []

# Bucle for y try-except
print("-" * 32)
for i in datos:
    try:
        valor = int(i)
        resultado = 100 / valor
    except ValueError:
        print(f"'{i}' no es un número entero válido.")
        print("-" * 106)
    except ZeroDivisionError:
        print(f"'{i}' no se puede dividir entre cero.")
        print("-" * 44)
    except Exception as error:
        print(f"'{i}' provocó un error inesperado: {error}")
        print("-" * 106)
    else:
        resultados_validos.append(resultado)

# Imprimir resultado
print(f"Lista de resultados exitosos: {resultados_validos}")
print("-" * 44)