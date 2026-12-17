import time

class Receta:
    def __init__(self, nombre, ingredientes, minutos_duracion):
        self.nombre = nombre
        self.ingredientes = ingredientes
        self.minutos_duracion = minutos_duracion
        
    def mostrar_ingredientes(self):
        print(f"\nLos ingredientes para {self.nombre} son:")
        for ingrediente in self.ingredientes:
            print(f" - {ingrediente}",  end=" ")
    
    def es_rapida(self):
        if self.minutos_duracion <= 15:
            return True
        else:
            return False
        
    def iniciar_temporizador_prueba(self):
        print(f"\nIniciamos la cuenta atrás de {self.nombre}")
        for restante in range(self.minutos_duracion, 0, -1):
            print(f"Faltan {restante} minutos")
            time.sleep(2)
        print(f"Tu {self.nombre} está listo")
        
receta_rapida = Receta("Huevos fritos", ["Huevos", "aceite", "sal"], 10)

receta_lenta = Receta("Tarta de queso", ["Queso crema","azúcar", "Mantequilla", "galletas", "mermelada de frambuesa"], 120)




if receta_rapida.es_rapida:
    print(f" La receta de {receta_rapida.nombre} es rápida")
    
receta_rapida.mostrar_ingredientes()
receta_rapida.iniciar_temporizador_prueba()

if receta_lenta.es_rapida == False:
    print(f"La receta de {receta_lenta.nombre} es lenta")

receta_lenta.mostrar_ingredientes()
receta_lenta.iniciar_temporizador_prueba()