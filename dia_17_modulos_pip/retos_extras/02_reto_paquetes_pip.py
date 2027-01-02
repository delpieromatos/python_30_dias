"""
RETO 02
Objetivo:
Agrupar un módulo dentro de una carpeta (paquete) para importarlo desde 
afuera y manejar un posible error de importación (`ModuleNotFoundError`) 
al verificar dependencias externas.

Requisitos:
1. Dentro del archivo llamado mensajes.py haz una función `bienvenida()`.
2. En 02_reto_paquetes_pip.py, importa el módulo del paquete usando 
`from mi_paquete import mensajes` y ejecuta `mensajes.bienvenida()`.
3. Agrega un bloque `try-except ModuleNotFoundError` intentando importar una librería externa 
que probablemente no tengas instalada (por ejemplo, `import pandas` o `import numpy`); si falla, 
muestra en consola qué comando `pip` usarías para instalarla o revisarla (`pip install ...`, `pip list`).
"""

# Importar módulo desde el paquete
from mi_paquete import mensajes

# Ejecutar función
mensajes.bienvenida()

# Usar try-except y comprobar pandas
try:
    import pandas

    print("El paquete 'pandas' ya está instalado.")
except ModuleNotFoundError:
    print("No se encontró la librería 'pandas'.")
    print("Para instalarla, ejecuta en tu terminal: pip install pandas")
    print("Para ver tus paquetes instalados usa: pip list")