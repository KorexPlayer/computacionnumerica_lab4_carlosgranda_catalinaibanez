import csv
import os

def cargar_caudal(ruta_csv):
    datos = {}
    with open(ruta_csv, mode="r", encoding="utf-8") as archivo:
        lectura = csv.DictReader(archivo)
        for fila in lectura:
            t = int(fila["t_dias"])
            datos[t] = float(fila["Q_m3s"])
    return datos

def cargar_lluvia(ruta_csv):
    datos = {}
    with open(ruta_csv, mode = "r", encoding="utf-8") as archivo:
        lectura = csv.DictReader(archivo)
        for fila in lectura:
            t = int(fila["t_h"]) 
            valor = fila["P_mm"].strip()
            if valor != "":
                datos[t] = float(valor)
    return datos

def main():
    pass