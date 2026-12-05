import numpy as np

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

def llenar_reina(fil : int, col : int):
    tablero[fil][col] = 2
    for i in range(5):              # llena vertical
        if tablero[i][col] == 0: 
            tablero[i][col] = 1
    
    for j in range(5):              # llena horizontal
        if tablero[fil][j] == 0: 
            tablero[fil][j] = 1
    
    i, j = fil - 1, col - 1         # llena diagonal arriba izq
    while i >= 0 and j >= 0:
        if tablero[i][j] == 0:
            tablero[i][j] = 1
        i, j = i - 1, j - 1
    
    i, j = fil + 1, col - 1         # llena diagonal arriba der
    while i <= 4 and j >= 0:
        if tablero[i][j] == 0:
            tablero[i][j] = 1
        i, j = i + 1, j - 1
    
    i, j = fil - 1, col + 1         # llena diagonal abajo izq
    while i >= 0 and j <= 4:
        if tablero[i][j] == 0:
            tablero[i][j] = 1
        i, j = i - 1, j + 1
    
    i, j = fil + 1, col + 1         # llena diagonal abajo der
    while i <= 4 and j <= 4:
        if tablero[i][j] == 0:
            tablero[i][j] = 1
        i, j = i + 1, j + 1

def colocar_reina(fil : int, col : int):
    if tablero[fil][col] == 0:
        llenar_reina(fil, col)
    elif tablero[fil][col] == 1:
        print("Perdiste!")
    elif tablero[fil][col] == 2:
        print("Ya hay una reina en este espacio")

print(tablero)
colocar_reina(2, 2)
colocar_reina(2, 3)
colocar_reina(2, 2)
colocar_reina(0, 1)
print(tablero)