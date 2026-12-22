#=================================================
# DÍA 7: Uso básico del bucle while y contadores
# FECHA: 21/12/2026
#=================================================

"""
Objetivo: 
Crear un contador progresivo del 1 al 5 e incrementar 
su valor en cada vuelta para comprender el ciclo de iteración 
y la condición de parada.
"""

# 1. Variable contadora (punto de partida)
contador = 1
limite = 5

print("=" * 32)
print("      SECUENCIA DE CONTEO")
print("=" * 32)

# 2. Bucle de iteración
while contador <= limite:
    print(f"Iteración N° {contador}")
    # Incremento (+1) para evitar un bucle infinito
    contador += 1

print("-" * 32)
print("Bucle finalizado correctamente.")
print("-" * 32)