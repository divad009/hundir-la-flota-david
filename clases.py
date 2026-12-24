from variables import BARCO, BARCOS_ESLORA, TAMANO_TABLERO, AGUA, AGUA_DISPARADA, TOCADO 
import numpy as np
import random


# Creamos la clase tablero
class Tablero:
    def __init__(self, id_jugador):
        """Crea un tablero vacio con sus barcos y disparos"""
        self.id_jugador = id_jugador
        self.filas = TAMANO_TABLERO
        self.columnas = TAMANO_TABLERO
        self.barcos = BARCOS_ESLORA
        self.tablero = np.full((self.filas, self.columnas), AGUA)
        self.disparos = np.full((self.filas, self.columnas), AGUA)

#Colocamos barcos
    def colocar_barcos(self):
        """Coloca los barcos al azar sin salirse ni pisarse"""
        for eslora, cantidad in self.barcos.items():
            for _ in range(cantidad):
                colocado = False
                while not colocado:
                    orientacion = random.choice(["E-O", "N-S"])
                    columna = random.randint(0, self.columnas - 1)
                    fila = random.randint(0, self.filas - 1)
                    casillas = []
                    for i in range(eslora):
                        if orientacion == "E-O":
                            casillas.append((fila, columna + i))
                        else:
                            casillas.append((fila + i, columna))
                    valido = True
                    for f, c in casillas:
                        if f < 0 or f >= self.filas or c < 0 or c >= self.columnas:
                            valido = False
                        elif self.tablero[f, c] != AGUA:
                            valido = False
                    if valido:
                        for f, c in casillas:
                            self.tablero[f, c] = BARCO
                        colocado = True

#recibir disparo 
    def recibir_disparo(self,fila,columna):
        """Recibe un disparo y devuelve agua, tocado o repetido"""
        casilla = self.tablero[fila, columna]
        if casilla == TOCADO or casilla == AGUA_DISPARADA:
            return "repetido"

        if casilla == BARCO:
            self.tablero[fila, columna] =TOCADO
            self.disparos[fila, columna] =TOCADO
            return "tocado"
        else:
            self.tablero[fila, columna] = AGUA_DISPARADA
            self.disparos[fila, columna] = AGUA_DISPARADA
            return "agua" 
    
    def mostrar(self, ocultar = False):
        """Muestra el tablero, ocultando barcos si se pide"""
        if ocultar:
            vista = self.disparos 
        else:
            vista = self.tablero    
        for fila in vista:
            print(" ".join(fila))
            




#  mi_prueba= Tablero(3)
#  mi_prueba.tablero[0][0] = "B"
#  def quedan_barcos(tablero):
#     for fila in tablero.tablero:
#         for casilla in fila:
#             if casilla == "B":
#                 return True
#     return False      

# print(quedan_barcos(mi_prueba))