# Definición de la clase CafeStarbucks
class CafeStarbucks:
    def __init__(self, nombre, tamano, precio):
        self.nombre = nombre
        self.tamano = tamano
        self.precio = precio
        self.extras = []

    def mostrar_info(self):
        print("Café:", self.nombre)
        print("Tamaño:", self.tamano)
        print("Extras:", self.extras)
        print("Precio final:", round(self.precio, 2), "€")
        print("-" * 30)

    # Añadir un extra y sumar su precio
    def anadir_extra(self, extra, precio_extra):
        self.extras.append(extra)
        self.precio += precio_extra

    # Quitar un extra y restar su precio
    def quitar_extra(self, extra, precio_extra):
        if extra in self.extras:
            self.extras.remove(extra)
            self.precio -= precio_extra
        else:
            print("No se puede quitar:", extra, "(no está en extras)")

    # Cambiar el tamaño del café y ajustar precio
    def cambiar_tamano(self, nuevo_tamano, diferencia_precio):
        self.tamano = nuevo_tamano
        self.precio += diferencia_precio

    # Aplicar descuento al precio final
    def aplicar_descuento(self, porcentaje):
        descuento = self.precio * (porcentaje / 100)
        self.precio -= descuento
