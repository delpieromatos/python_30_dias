"""
Enunciado:
Simula la selección de una opción en un sistema (por ejemplo: 
menú de un juego, cajero automático, convertidor de unidades o 
selección de idioma). Declara una variable con la opción elegida 
(número o cadena) y usa `if-elif-else` para responder a cada opción 
disponible y mostrar un mensaje por defecto si la opción no existe.
"""

# Opción seleccionada en el menú
opc_elegida = 2

print("=" * 28)
print("       MENÚ PRINCIPAL")
print("=" * 28)
print("1. Iniciar Partida")
print("2. Cargar Partida")
print("3. Configuración")
print("4. Salir")
print("-" * 28)
print(f"Opción seleccionada: {opc_elegida}")
print("-" * 52)

if opc_elegida == 1:
    print("Iniciando una nueva partida...")
elif opc_elegida == 2:
    print("Cargando los datos de tu última partida guardada...")
elif opc_elegida == 3:
    print("Abriendo la configuración...")
elif opc_elegida == 4:
    print("Saliendo del juego. ¡Hasta pronto!")
else:
    print("Opción no válida. Seleccione una opción del 1 al 4.")
print("-" * 52)