import random

class Reserva:
    def __init__(self, usuario, vuelo, asiento):
        self.usuario = usuario
        self.vuelo = vuelo
        self.codigo = random.randint(1000, 9999)
        self.asiento = asiento
