"""
Enunciado:
Plantea un escenario de evaluación o aprobación (por ejemplo: 
acceso a una plataforma, requisitos de beca, descuento en tienda 
o estado del clima). Declara variables numéricas o booleanas y 
combina al menos dos operadores lógicos (and, or, not) con 
comparaciones relacionales para determinar si se cumple el objetivo.
"""

# Criterios para otorgar un descuento
total_productos = 15
valor_productos = 120
pago_tarjeta = True

# Evaluación lógica
cumple_productos = total_productos >= 10
cumple_valor = valor_productos >= 100

descuento_aprobado = (cumple_productos or cumple_valor) and pago_tarjeta

print("=" * 36)
print("  SISTEMA EVALUADOR DE DESCUENTOS")
print("=" * 36)
print(f"Total de productos comprados: {total_productos}")
print(f"Valor de productos: {valor_productos} soles")
print(f"¿Paga con tarjeta?: {pago_tarjeta}")
print("=" * 36)
print(f"¿Descuento aprobado?: {descuento_aprobado}")
print("=" * 36)