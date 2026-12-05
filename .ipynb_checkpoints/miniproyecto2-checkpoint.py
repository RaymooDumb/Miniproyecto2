import numpy as np

tablero = np.array([
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
])

def llenar_inhabilitado(fil : int, col : int):
    for i in range(5):
        tablero[i][col] = 1
    for j in range(5):
        tablero[fil][j] = 1

print(tablero)
llenar_inhabilitado(3, 3)
print(tablero)