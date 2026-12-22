"""
Enunciado:
Genera una secuencia numérica mediante un bucle `while`. Aplica la instrucción 
`continue` para omitir ciertos números (por ejemplo, números impares o un valor prohibido) 
y `break` para detener el proceso si se cumple una condición crítica.
"""
# Recorrido del 1 al 10
numero = 0

print("=" * 36)
print("   FILTRADO DE SECUENCIA NUMÉRICA")
print("=" * 36)

while numero < 10:
    numero += 1

    # Omitir el número 4
    if numero == 4:
        print(f"Número {numero} omitido.")
        continue
    # Interrumpir la ejecución del número 7
    if numero == 7:
        print(f"Número {numero} alcanzado.")
        break

    print(f"Número: {numero}")
print("Proceso de filtrado finalizado.")