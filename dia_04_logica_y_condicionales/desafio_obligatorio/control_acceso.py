"""
Enunciado:
Plantea una situación de verificación (por ejemplo: validar 
la temperatura de una máquina, el saldo de una cuenta bancaria, 
la velocidad de un vehículo o el estado de una puerta). 
Usa una estructura `if-else` para evaluar si el valor cumple 
con una regla de negocio e imprime un reporte descriptivo para cada escenario.
"""

# Estado de cuenta bancaria
saldo_disponible = 250
monto_retirar = 300

print("=" * 36)
print("    SISTEMA DE CAJERO AUTOMÁTICO")
print("=" * 36)
print(f"Saldo actual: {saldo_disponible} soles")
print(f"Monto a retirar: {monto_retirar} soles")
print("-" * 36)

if saldo_disponible >= monto_retirar:
    saldo_restante = saldo_disponible - monto_retirar
    print("Operación exitosa. Puede retirar su dinero.")
    print(f"Saldo restante: {saldo_restante} soles")
else:
    print("Retiro fallido. Fondos insuficientes.")
print("-" * 36)