import numpy as np

wincon : bool
profMax : int = 4
pasosMax : int = 4

tablero = np.array([
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
])
# 0 = vacio
# 1 = en ataque
# 2 = reina aqui

tableroSim = tablero.copy()

def llenar_reina(tab, fil : int, col : int): # cuando una reina se pone en el tablero o simulacion se llama a esta funcion
    tab[fil][col] = 2
    for i in range(5):              # llena vertical
        if tab[i][col] == 0: 
            tab[i][col] = 1
    
    for j in range(5):              # llena horizontal
        if tab[fil][j] == 0: 
            tab[fil][j] = 1
    
    i, j = fil - 1, col - 1         # llena diagonal arriba izq
    while i >= 0 and j >= 0:
        if tab[i][j] == 0:
            tab[i][j] = 1
        i, j = i - 1, j - 1
    
    i, j = fil + 1, col - 1         # llena diagonal arriba der
    while i <= 4 and j >= 0:
        if tab[i][j] == 0:
            tab[i][j] = 1
        i, j = i + 1, j - 1
    
    i, j = fil - 1, col + 1         # llena diagonal abajo izq
    while i >= 0 and j <= 4:
        if tab[i][j] == 0:
            tab[i][j] = 1
        i, j = i - 1, j + 1
    
    i, j = fil + 1, col + 1         # llena diagonal abajo der
    while i <= 4 and j <= 4:
        if tab[i][j] == 0:
            tab[i][j] = 1
        i, j = i + 1, j + 1

def colocar_reina(fil : int, col : int):    # funcion llamada al intentar colocar una reina
    if tablero[fil][col] == 0:
        llenar_reina(tablero, fil, col)
        tableroSim = tablero.copy()
    elif tablero[fil][col] == 1:
        print("Perdiste!")
    elif tablero[fil][col] == 2:
        print("Ya hay una reina en este espacio")

# estado, si no se encuentran movimientos significa que:
# false = perdiste
# true  = ganaste
def backtracking(tab, prof : int = 0, estado : bool = False):
    if not np.any(tab == 0):    # se llama cuando no hay movimientos posibles
        return estado
    if prof > profMax:
        return False    # fallo automatico, no es viable
    for i in range(5):
        for j in range(5):
            if(tab[i][j] == 0):
                tableroAux = tab.copy()
                llenar_reina(tableroAux, i, j)
                #print(not estado, prof + 1)
                #print(tableroAux)
                if backtracking(tableroAux, prof + 1, not estado) == True:
                    if prof == 0:
                        #print(f"Ruta viable en ({i}, {j})")
                        return {
                            "fila" : j,
                            "columna" : i
                        }
                    return True
    #print("Retorno")
    if prof == 0:
        return {
            "fila" : 9,
            "columna" : 9
        }
    return False

colocar_reina(1, 0)
backtracking(tablero)