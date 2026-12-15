# Defino la clase (el molde)
class Flanera:
    def __init__(self, sabor, tamaño):
        self.sabor = sabor
        self.tamaño = tamaño

    # Método que muestra la información del flan
    def mostrar_info(self):
        print("Sabor del flan:", self.sabor)
        print("Tamaño del flan:", self.tamaño)


# Creo los objetos (flanes)
flan1 = Flanera("vainilla", "grande")
flan2 = Flanera("chocolate", "pequeño")

# Muestro los valores de cada objeto
flan1.mostrar_info()
flan2.mostrar_info()


class Alumno:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    def mostrar_info(self):
        print(self.nombre)
        print(self.edad)
        
tabernero = Alumno("Adrián", 17)
tabernero.mostrar_info()