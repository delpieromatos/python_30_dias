"""
Enunciado:
Declara una variable con una puntuación numérica (por ejemplo: de 0 a 100 o de 0 a 20). 
Convierte dicho puntaje a una escala cualitativa (ej. Letras 'A', 'B', 'C', 'D', 'F' o 
etiquetas como 'Excelente', 'Bueno', 'Regular', 'Deficiente'). Asegúrate de manejar 
posibles valores inválidos (como notas negativas o mayores al límite) 
usando adecuadamente las ramas `if`, `elif` y `else`.
"""

# Puntaje de examen (0 - 20)
puntaje = 18

print("=" * 44)
print("            EVALUACIÓN ACADÉMICA")
print("=" * 44)
print(f"Puntaje obtenido: {puntaje}/20")

if puntaje < 0 or puntaje > 20:
    calificacion = "Puntaje fuera de rango."
elif puntaje >= 18:
    calificacion = "AD (Logro destacado.)"
elif puntaje >= 15:
    calificacion = "A (Logro esperado.)"
elif puntaje >= 11:
    calificacion = "B (En proceso.)"
else:
    calificacion = "C (En inicio.)"

# Resultado de calificación
print("-" * 44)
print(f"Calificación final: {calificacion}")
print("-" * 44)