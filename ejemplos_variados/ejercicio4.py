# =============================================================================
# EJERCICIO 4.4: Resumen de puntos en una partida de juegos de mesa
# Estructura: lista de tuplas (nombre_jugador, puntos_obtenidos)
# Un jugador aparece varias veces (una por ronda).
# =============================================================================

# Partida con un único ganador claro (Marta: 69 puntos)
rondas_partida = [
    ("Ana", 10), ("Luis", 7), ("Marta", 12), ("Pedro", 5), ("Lola", 9),
    ("Ana", 5), ("Luis", 9), ("Marta", 14), ("Pedro", 11), ("Lola", 6),
    ("Ana", 8), ("Luis", 6), ("Marta", 8), ("Pedro", 7), ("Lola", 12),
    ("Ana", 12), ("Luis", 10), ("Marta", 15), ("Pedro", 9), ("Lola", 4),
    ("Ana", 7), ("Luis", 8), ("Marta", 10), ("Pedro", 6), ("Lola", 10),
    ("Ana", 9), ("Luis", 5), ("Marta", 10),
]

# Partida con EMPATE en cabeza (Ana y Luis suman lo mismo)
rondas_partida_empate = [
    ("Ana", 10), ("Luis", 12), ("Marta", 5),
    ("Ana", 15), ("Luis", 13), ("Marta", 8),
    ("Ana", 5), ("Luis", 5), ("Marta", 6),
]

# Partida donde cada jugador juega una sola ronda
rondas_partida_una_ronda = [("Ana", 20), ("Luis", 35), ("Marta", 15)]

# Partida con puntuaciones negativas (penalizaciones)
rondas_partida_con_penalizaciones = [
    ("Ana", 10), ("Luis", -5), ("Marta", 7),
    ("Ana", -3), ("Luis", 8), ("Marta", -10),
    ("Ana", 6), ("Luis", 4), ("Marta", 2),
]

# Lista vacía para probar casos límite
rondas_partida_vacia = []


diccionario_jugadores = {}


def totales_por_jugador(rondas):
    totales = {}
    
    for nombre, puntos in rondas:
        totales[nombre] = totales.get(nombre, 0) + puntos
    
    return totales


def ganador(totales_jugador):
    puntuacion_maxima = max(totales_jugador.values())
    nombre_ganador = max(totales_jugador, key=totales_jugador.get)
    return nombre_ganador, puntuacion_maxima

def estadisticas(totales_jugador):
    valores = totales_jugador.values()
    return sum(valores), max(valores), min(valores)    



# print(totales_por_jugador(rondas_partida))

totales = totales_por_jugador(rondas_partida)
jugador_ganador = ganador(totales_por_jugador(rondas_partida))

print(jugador_ganador)
print(estadisticas(totales))

