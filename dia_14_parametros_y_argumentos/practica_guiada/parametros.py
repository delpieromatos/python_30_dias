#========================================
# DÍA 14: Parámetros y Argumentos
# FECHA: 29/12/2026
#========================================

# 1. Parámetros posicionales y por palabra clave (cambiando el orden)
def mostrar_nombre_completo(nombre, apellido):
    print(f"Nombre completo: {nombre} {apellido}")

mostrar_nombre_completo("Ana", "López")                          # Posicional
mostrar_nombre_completo(apellido="López", nombre="Ana")      # Por palabra clave


# 2. Parámetro con valor por defecto
def presentar_usuario(nombre, apellido, alias="sin alias"):
    print(f"{nombre} {apellido} (Alias: {alias})")

presentar_usuario("Carlos", "Ruiz")                   # Usa el valor por defecto
presentar_usuario("Carlos", "Ruiz", "DevCarlos")      # Sobrescribe el valor


# 3. Número arbitrario de argumentos (*args)
def impirmir_en_mayusculas(*textos):
    for texto in textos:
        print(texto.upper())

impirmir_en_mayusculas("hola", "python", "día 14")