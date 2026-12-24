from clases import Tablero
from funciones import mostrar_instrucciones, pedir_coordenadas, disparo_maquina, quedan_barcos

mostrar_instrucciones()

tablero_jugador = Tablero("jugador")
tablero_maquina = Tablero("maquina")
tablero_jugador.colocar_barcos()
tablero_maquina.colocar_barcos()

partida_terminada = False

while not partida_terminada:
    # Turno del jugador: sigue mientras acierte
    while True:
        print("\nTu tablero:")
        tablero_jugador.mostrar()
        print("\nTablero de la máquina:")
        tablero_maquina.mostrar(ocultar=True)

        fila, columna = pedir_coordenadas()
        resultado = tablero_maquina.recibir_disparo(fila, columna)

        if resultado == "repetido":
            print("Ya habías disparado ahí. Prueba otra casilla.")
            continue
        if resultado == "tocado":
            print("¡Tocado!")
            if not quedan_barcos(tablero_maquina):
                print("¡Has ganado!")
                partida_terminada = True
                break
            continue
        print("Agua.")
        break

    if partida_terminada:
        break

    # Turno de la máquina: sigue mientras acierte
    while True:
        fila, columna = disparo_maquina(tablero_jugador)
        resultado = tablero_jugador.recibir_disparo(fila, columna)
        print(f"La máquina dispara a ({fila}, {columna}): {resultado}")
        if resultado == "tocado":
            if not quedan_barcos(tablero_jugador):
                print("La máquina gana.")
                partida_terminada = True
                break
            continue
        break