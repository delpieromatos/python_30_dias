"""
Enunciado:
Elige una frase, lema o título de tu preferencia. Usa operadores de cadenas 
para calcular su longitud con len(), repite un elemento o adorno visual con 
el operador *, concatena una etiqueta o prefijo con +, y realiza al menos una 
comparación relacional sobre su tamaño o contenido.
"""

# Datos iniciales
frase = "Uno nunca termina de conocerse"
etiqueta = "[Recordatorio]"

# Operaciones con cadenas
longitud = len(frase)
adorno = "⏕ " * 5
titular = etiqueta + " " + frase

# Comparación de tamaño
es_frase_larga = longitud > 20

# Salida en consola
print("=" * 36)
print("         ANALIZADOR DE TEXTO")
print("=" * 36)

print(f"Titular generado: {titular}")
print(f"Decorador: {adorno}")
print(f"Longitud de frase: {longitud} caracteres")
print(f"¿La frase es larga?: {es_frase_larga}")
print("=" * 36)