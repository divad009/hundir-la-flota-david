import random
from variables import BARCO, TAMANO_TABLERO, AGUA, TOCADO, AGUA_DISPARADA


def mostrar_instrucciones():
    print("¡Bienvenido a Hundir la flota!")
    print("Dispara indicando fila y columna, del 0 al 9.")
    print("Si aciertas, vuelves a disparar. Si fallas, dispara la máquina.")
    print(f"{BARCO} = barco, {AGUA} = agua, {TOCADO} = tocado, {AGUA_DISPARADA} = agua disparada")
    print("Gana quien hunda primero todos los barcos del rival.")

    
def pedir_coordenadas():
    while True:
        try:
            fila = int(input("Fila (0-9): "))
            columna = int(input("Columna (0-9): "))
        except ValueError:
            print("Escribe un número del 0 al 9")
            continue
        if 0 <= fila <= TAMANO_TABLERO - 1 and 0 <= columna <= TAMANO_TABLERO - 1:
            return fila, columna
        print("Coordenadas fuera del tablero")

def disparo_maquina(tablero):
    while True:
        fila = random.randint(0, TAMANO_TABLERO - 1)
        columna = random.randint(0, TAMANO_TABLERO - 1)
        if tablero.disparos[fila, columna] == AGUA:
            return fila, columna


def quedan_barcos(tablero):
    for fila in tablero.tablero:
        for casilla in fila:
            if casilla == BARCO:
                return True
    return False        