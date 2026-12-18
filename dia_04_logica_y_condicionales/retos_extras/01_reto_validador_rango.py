"""
Enunciado:
Declara una variable numérica que represente una medición 
o puntuación (por ejemplo: temperatura corporal, nivel de 
batería, velocidad o calificación). Usa operadores relacionales 
(>, <, ==) y lógicos (and, or) dentro de un `if-else` 
para verificar si el valor se encuentra dentro de un rango 
seguro o esperado.
"""

# Estado de batería
bateria = 100
limite_maximo = 100

print("----- MONITOREO DE BATERÍA -----")
print(f"Batería actual: {bateria} %")

if bateria == limite_maximo:
    print("Batería cargada al máximo.")
else:
    print("Carga incompleta")
print("-" * 32)