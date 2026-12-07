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
            continue #tenemos uno que falta por ende lo saltamos
        tiempos_horas.append(float(fila["t_h"]))
        lluvia_acumulada_mm.append(float(fila["P_mm"]))

print("Datos leídos:", len(tiempos_horas))