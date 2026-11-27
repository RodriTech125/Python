import random

# Crear matriz vacía
#RODRIGO BRITEZ VILLALBA 6966108
M = 3
N = 3
matriz = []

# Cargar la matriz con datos ingresados por el usuario
#RODRIGO BRITEZ VILLALBA 6966108
print("Ingrese los elementos de la matriz:")
for i in range(M):
    fila = []
    for j in range(N):
        num = int(input(f"Ingrese el elemento ({i},{j}): "))
        fila.append(num)
    matriz.append(fila)

# Imprimir la matriz
#RODRIGO BRITEZ VILLALBA
print("\nMatriz cargada:")
for fila in matriz:
    print(fila)

# Seleccionar fila y columna aleatoria
#RODRIGO BRITEZ VILLABA
fila_elim = random.randint(0, M - 1)
col_elim = random.randint(0, N - 1)
print(f"\nSe eliminará la fila {fila_elim} y la columna {col_elim}")

# Sumar los elementos excepto los de esa fila y columna
#RODRIGO BRITEZ VILLALBA 6966108
suma = 0
for i in range(M):
    for j in range(N):
        if i != fila_elim and j != col_elim:
            suma += matriz[i][j]

print("La suma de los elementos restantes es:", suma)
