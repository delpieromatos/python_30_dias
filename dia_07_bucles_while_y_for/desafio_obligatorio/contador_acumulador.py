"""
Enunciado:
Elige un escenario de acumulación (por ejemplo: sumar las ventas del día, 
calcular la distancia total recorrida en varias etapas o acumular puntos 
en un juego). Usa un bucle `while` con una variable acumuladora para 
procesar una serie de números hasta alcanzar un límite determinado.
"""

# Suma acumulada de puntos
partida = 1
total_partidas = 4
puntaje_partida = 50
total_puntaje = 0 

print("=" * 60)
print("                   ACUMULADOR DE PUNTOS")
print("=" * 60)

while partida <= total_partidas:
    total_puntaje += puntaje_partida
    print(f"Partida {partida}: Se agregaron {puntaje_partida} puntos | Acumulado: {total_puntaje} puntos")
    partida += 1

print("-" * 60)
print(f"Fondo total: {total_puntaje} puntos")
print("-" * 60)