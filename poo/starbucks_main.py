# Importamos clases de CafeStarbucks.py
from starbucks import CafeStarbucks

# Crear un café
cafe1 = CafeStarbucks("Latte", "mediano", 3.50)

# Mostrar información inicial
cafe1.mostrar_info()

# Añadir extras
cafe1.anadir_extra("leche de avena", 0.50)
cafe1.anadir_extra("sirope de vainilla", 0.70)

# Cambiar tamaño
cafe1.cambiar_tamano("grande", 0.60)

# Aplicar descuento
cafe1.aplicar_descuento(10)

delattr(cafe1, "tamano")

# Mostrar información final
if hasattr(cafe1, "tamano") == True:
    cafe1.mostrar_info()