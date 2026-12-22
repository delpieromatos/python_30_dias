"""
Enunciado:
Crea un sistema con opciones numéricas o de texto que se mantenga 
ejecutando indefinidamente dentro de un `while True`, procesando 
opciones hasta que el usuario seleccione explícitamente la opción 
de salir (usando la instrucción `break`).
"""

# Menú de una tienda
opcion = 0

print("=" * 36)
print("        SISTEMA DE ATENCIÓN")
print("=" * 36)

# Bucle principal del programa
while True:
    print("----- MENÚ DE OPERACIONES -----")
    print("1. Ver productos")
    print("2. Comprar producto")
    print("3. Salir")

    opcion += 1

    print(f"Opción seleccionada: {opcion}")

    # Evalúa las opciones
    if opcion == 1:
        print("Mostrando lista de productos...")

    elif opcion == 2:
        print("Producto comprado exitosamente...")

    elif opcion == 3:
        print("Gracias por su visita. ¡Hasta luego!")
        # Detiene el bucle
        break

    else:
        print("Opción no válida")