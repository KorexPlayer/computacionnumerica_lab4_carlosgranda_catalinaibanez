# Vandermonde y Lagrange
# pregunta que hay que responder 
# ¿Cuándo y cuánto fue el peak de la crecida?

import csv

# primero leemos los datos del csv
tiempo_en_dias = []
caudal_m3s = []

with open("data/caudal_maule.csv") as archivo:
    lector = csv.DictReader(archivo)
    for filita in lector:
        tiempo_en_dias.append(float(filita["t_dias"]))
        caudal_m3s.append(float(filita["Q_m3s"]))

print("Datos leídos:", len(tiempo_en_dias))

# aqui elegimos los 4 nodos que pide la pregunta que es de 22 al 25 de junio
nodos_elegidos = [0, 1, 2, 3]

nodos_t = []
nodos_Q = []

for i in range(len(tiempo_en_dias)):
    if tiempo_en_dias[i] in nodos_elegidos:
        nodos_t.append(tiempo_en_dias[i])
        nodos_Q.append(caudal_m3s[i])

print("Nodos t:", nodos_t)
print("Valores Q:", nodos_Q)

# Armamos la matriz de Vandermonde A y el vector B
matriz_A = []

for t in nodos_t:
    filita = [t**3, t**2, t, 1]
    matriz_A.append(filita)

vector_B = []
for q in nodos_Q:
    vector_B.append(q)

print("Matriz A:")
for filita in matriz_A:
    print("  ", filita)
print("Vector B:", vector_B)