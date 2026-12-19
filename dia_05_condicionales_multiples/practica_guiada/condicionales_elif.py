#=======================================================================
# DÍA 5: Clasificación por rangos de velocidad usando if, elif y else.
# FECHA: 18/12/2026
#=======================================================================

"""
Objetivo:
Evaluar el valor de una variable de velocidad e identificar la categoría correspondiente aplicando una estructura condicional múltiple.
"""

# Variable de entrada (velocidad en km/h)
velocidad =  75

print("=" * 32)
print("    DIAGNÓSTICO DE VELOCIDAD")
print("=" * 32)
print(f"Velocidad registrada: {velocidad} km/h")
print("-" * 44)

# Evaluación con if - elif - else
if velocidad <= 0:
    print("Estado: Vehículo detenido.")
elif velocidad <= 30:
    print("Estado: Velocidad baja.")
elif velocidad <= 80:
    print("Estado: Velocidad moderada.")
elif velocidad <= 120:
    print("Estado: Velocidad alta.")
else:
    print("Exceso de velocidad no permitida.")
print("=" * 44)