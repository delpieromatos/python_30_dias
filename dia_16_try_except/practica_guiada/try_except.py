#===========================================
# DÍA 16: Manejo de errores (try-except)
# FECHA: 31/12/2026
#===========================================

# 1. Estructura básica_ try - except - else - finally
numero_uno = 10
numero_dos = 2    # Prueba cambiarlo a "2" (str) para provocar un TypeError

try:
    resultado = numero_uno + numero_dos
    print(f"Resultado de la suma: {resultado}")
except TypeError as error:
    print(f"Error de tipo detectado: {error}")
else:
    print("La suma se ejecutó sin ningún error.")
finally:
    print("Bloque finally: esto se ejecuta siempre")


# 2. Capturando múltiples excepciones específicas (ValueError y ZeroDivisionError)
entradas = ["5", "0", "abc"]

for dato in entradas:
    print(f"Probando división 100 / '{dato}':")
    try:
        divisor = int(dato)
        division = 100 / divisor
    except ValueError:
        print("--> ValueError: El texto ingresado no es un número entero válido")
    except ZeroDivisionError:
        print("--> ZeroDivisionError: No se puede dividir entre cero")
    except Exception as error:
        print(f"--> Error inesperado: {error}")
    else:
        print(f"División existosa: {division}")