"""
Enunciado:
Crea un escenario que requiera dos niveles de verificación 
(por ejemplo: para ingresar a un juego, primero verificar 
si el usuario está conectado y luego si tiene el pase VIP; 
o para un descuento, verificar si es cliente registrado y 
luego si su compra supera un monto mínimo). Implementa un 
`if-else` dentro de otro `if-else`.
"""
# Datos del cliente
cliente_registrado = True
valor_compra = 120

print("=" * 36)
print("       EVALUACIÓN DE DESCUENTO")
print("=" * 36)

if cliente_registrado:
    print("Cliente registrado.")
    # Condición anidada
    if valor_compra >= 100:
        print("Descuento aplicado a su compra.")
    else:
        print("Descuento denegado. Su compra debe ser mayor a 100 soles.")
else:
    print("Solicitud de descuento rechazada. Usted no está registrado.")