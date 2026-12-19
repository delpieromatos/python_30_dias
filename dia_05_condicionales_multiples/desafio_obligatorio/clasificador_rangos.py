"""
Enunciado:
Selecciona una temática con al menos 3 o 4 categorías numéricas o conceptuales 
(por ejemplo: clasificar el nivel de un jugador según sus puntos, determinar 
la etapa de la vida según la edad, evaluar el riesgo según la temperatura o 
categorizar el precio de un producto). Usa una estructura `if-elif-else` para 
clasificar el valor en su categoría correcta e imprime un reporte descriptivo claro.
"""

# Edad de una persona
edad = 25

print("=" * 36)
print("  SISTEMA DE CLASIFICACIÓN DE EDAD")
print("=" * 36)
print(f"Edad actual: {edad} años")

if edad >= 60:
    etapa = "Vejez (60 en adelante)"
elif edad >= 30:
    etapa = "Adultez (30 - 59)"
elif edad >= 18:
    etapa = "Juventud (18 - 29 años)"
elif edad >= 12:
    etapa = "Adolescencia (12 - 17 años)"
elif edad >= 0:
    etapa = "Infancia (0 - 11 años)"
else:
    etapa = "Edad inválida."

# Resultado de la clasificación de edad
print("-" * 36)
print(f"Resultado: Usted fue clasificado en la etapa de: \n{etapa}")
print("-" * 36)