"""
Enunciado:
Proyecto 1 — Sistema de Facturación y Evaluación de Clientes

Objetivo: 
Crear un script que evalúe una compra e imprima una factura detallada en 
consola integrando únicamente los conceptos de la **Semana 1** (variables, 
tipos de datos, operadores y condicionales `if-elif-else` con `and`/`or`).
"""
# Datos de entrada
nombre_cliente = "Carlos"
tipo_cliente = "VIP"          # Opciones: VIP, REGULAR, NUEVO
subtotal = 320.0
cantidad_productos = 8
pago_tarjeta = True
igv = 0.18                    # 18% de IGV

# Condicionales if-elif-else
print("=" * 38)
print(" SISTEMA DE FACTURACIÓN Y EVALUACIÓN")
print("=" * 38)
# Reglas:
# - 20% si es "VIP" o el subtotal es mayor a 500
# - 10% si es "REGULAR" y compra 5 o más productos

if tipo_cliente == "VIP" or subtotal > 500:
    porcentaje_descuento = 0.20
    motivo_descuento = "Descuento VIP / Compra alta"

elif tipo_cliente == "REGULAR" and cantidad_productos >= 5:
    porcentaje_descuento = 0.10
    motivo_descuento = "Descuento REGULAR"
else:
    porcentaje_descuento = 0.0
    motivo_descuento = "Sin descuento aplicado."

# 1. Descuento principal
monto_descuento = subtotal * porcentaje_descuento
subtotal_descuento = subtotal - monto_descuento

# 2. Descuento adicional por tarjeta (5%)
if pago_tarjeta :
    descuento_tarjeta = subtotal_descuento * 0.05
else:
    descuento_tarjeta = 0.0

# 3. IGV (18%)
monto_base = subtotal_descuento - descuento_tarjeta
monto_igv = monto_base * igv

# 4. Total a pagar
total_pagar = monto_base + monto_igv

# Impresión de la factura
print("           FACTURA DE COMPRA")
print("-" * 38)
print(f"Cliente: {nombre_cliente} | Tipo: {tipo_cliente}")
print(f"Productos comprados: {cantidad_productos}")
print(f"Subtotal inicial: S/{subtotal:.2f}")
print(f"Descuento principal: {monto_descuento:.2f}")
print(f"Descuento por tarjeta: {descuento_tarjeta:.2f}")
print(f"IGV (18%): {monto_igv:.2f}")
print(f"Total: {total_pagar:.2f}")
print("-" * 38)