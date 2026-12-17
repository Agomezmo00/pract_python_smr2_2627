import random

class mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.energia = 50
        self.hambre = 50

    def comer(self):
        cantidad = random.randint(10,25)
        self.hambre = self.hambre - cantidad
        if self.hambre < 0:
            self.hambre = 0
        print("Tu mascota ha comido: ", cantidad)

    def jugar(self):
        if self.energia >= 20:
            self.energia = self.energia - 20
            self.hambre = self.hambre + 15
        else:
            print("Tu mascota esta muy cansada para jugar")
        print("La energia de tu mascota es: ", self.energia)   
        
    def estado(self):
        print("El nombre de tu mascota es:", self.nombre)
        print("Tu mascota tiene:", self.energia ," de energia")
        print("Tu mascota tiene:", self.hambre ," de hambre")

mi_mascota = input("Dime el nombre de tu mascota:" )
print("1. Comer\n 2. Jugar \n 3.Ver estado\n 4. Salir")
eleccion = int(input("Dime que quieres ver de tu mascota: "))
m = mascota(mi_mascota)
while True:
    if eleccion == 1:
        m.comer()
        eleccion = int(input("Elije otra opción"))
    elif eleccion == 2:
        m.jugar()
        eleccion = int(input("Elije otra opción"))
    elif eleccion == 3:
        m.estado()
        eleccion = int(input("Elije otra opción"))
    elif eleccion == 4:
        print("Adios")
        break
    else:
        print("Pon una opcion valida")
        eleccion = input("Elije otra opción")