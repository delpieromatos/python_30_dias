"""
Enunciado:
Crea al menos 3 expresiones numéricas usando distintos operadores 
(por ejemplo: residuo/módulo %, potencia **, división entera //, 
o suma/resta). Evalúa los resultados mediante operadores relacionales 
(>, <, ==, !=) e imprime cada cálculo junto a su verificación lógica.
"""

# Operación 1: Verificación de número par
numero = 16
es_par = (numero % 2) == 0

# Operación 2: Potencia comparada con un límite
base = 10
exponente = 3
resultado = base ** exponente
supera_limite = resultado > 100

# Operación 3: Conversión de horas a días
total_horas = 60
dias_completos = total_horas // 24
horas_restantes = total_horas % 24

print("=" * 36)
print("     EVALUACIÓN DE EXPRESIONES")
print("=" * 36)
print(f"¿El número {numero} es par?: {es_par}")
print(f"{base} ^ {exponente} = {resultado} | ¿Supera el límite de 100?: {supera_limite}")
print(f"{total_horas} horas equivalen a {dias_completos} días y {horas_restantes} horas")