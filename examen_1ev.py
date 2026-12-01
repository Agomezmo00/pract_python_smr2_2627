habitantes = [
    ("Elena Gómez Martín", 34),
    ("Antonio Ruiz Navarro", 68),
    ("Lucía Fernández Castro", 8),
    ("Manuel Ortega Serrano", 74),
    ("Carlos Mendoza Jiménez", 22),
    ("Carmen Vargas Molina", 65),
    ("Sofía Herrera Delgado", 17),
    ("Francisco Morales Romero", 91),
    ("Javier Silva Domínguez", 49),
    ("Isabel Ramos Gutiérrez", 70),
    ("Mateo Torres Vázquez", 15),
    ("Teresa Blanco Gil", 82)
]


candidatos = []

for nombre, edad in habitantes:
    if edad >= 18 and edad < 70:
        candidatos.append((nombre, edad))

print(candidatos)

# Ejercicio 2
altura = input("Dime la altura en formato pies-pulgadas:\n")

partes_altura = altura.split("-")
pies = partes_altura[0]
pulgadas = partes_altura[1]

altura_cm = (int(pies)*30.48)+(int(pulgadas)*2.54)
print("Tu altura en cm es: ",altura_cm)


#Ejercicio 3
libros = [
    "El Quijote",
    "Rayuela",
    "La sombra del viento",
    "Cien años de soledad",
    "Don Juan Tenorio",
    "Fortunata y Jacinta",
]

posicion = 0
puntos = 7
palabra = "luna"

if puntos > 5:
    posicion = posicion + 2
else:
    posicion = posicion + 1

for letra in palabra:
    if letra == "u":
        posicion = posicion + 1  
    elif letra == "a":
        posicion = posicion + 2

contador = 0
while contador < 3:
    puntos = puntos - 2
    contador = contador + 1

if puntos % 2 == 0:
    posicion = posicion - 1
elif puntos > 3:
    posicion = posicion - 2
else:
    posicion = posicion - int("3")

print(libros[posicion])
print(libros[2])


def sumar(a, b):
    return a + b

sumar(2,3)
print(sumar(2,3))