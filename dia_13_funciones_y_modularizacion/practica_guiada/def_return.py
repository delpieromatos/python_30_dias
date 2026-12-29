#========================================
# DÍA 13: Funciones (def) y return
# FECHA: 28/12/2026
#========================================

# 1. Función simple sin parámetros ni retorno (devuelve None)
def mostrar_bienvenida():
    print("Bienvenido a un nuevo día")

mostrar_bienvenida()
resultado_vacio = mostrar_bienvenida()
print(f"Valor retornado por una función si return: {resultado_vacio}")


# 2. Función con parámetros que solo imprime (no guarda el resultado)
def sumar_e_imprimir(a, b):
    print(f"Suma directa en pantalla: {a + b}")
sumar_e_imprimir(10, 5)


# 3. Función con 'return' (devuelve el valor para reutilizarlo)
def sumar_con_return(a, b):
    total = a + b
    return total

resultado = sumar_con_return(10, 5)
print(f"Resultado guardado en variable: {resultado}")
print(f"Podemos seguir con él (x2): {resultado * 2}")