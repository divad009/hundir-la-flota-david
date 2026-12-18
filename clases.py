# Creamos la clase tablero
class Tablero:
    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        self.matriz = []
        for casilla in range(filas):
            self.matriz.append(["~"] * columnas)

    def mostrar(self):
        for fila in self.matriz:
            print(" ".join(fila))


mi_tablero = Tablero(10, 10)
mi_tablero.mostrar()