# Interpolación de Newton
# tenemos que recuperar los datos perdidos

import csv

# 1. Leemos la tabla del csv
tiempos_horas = []
lluvia_acumulada_mm = []

with open("data/lluvia_talca.csv") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        if fila["P_mm"] == "":
            continue  #tenemos uno que falta por ende lo saltamos
        tiempos_horas.append(float(fila["t_h"]))
        lluvia_acumulada_mm.append(float(fila["P_mm"]))

print("Datos leídos:", len(tiempos_horas))

# Elijo 5 nodos cualquiera
nodos_elegidos = [39, 42, 45, 51, 54]

nodos_t = []
nodos_P = []

for i in range(len(tiempos_horas)):
    if tiempos_horas[i] in nodos_elegidos:
        nodos_t.append(tiempos_horas[i])
        nodos_P.append(lluvia_acumulada_mm[i])

print("Nodos t:", nodos_t)
print("Valores P:", nodos_P)