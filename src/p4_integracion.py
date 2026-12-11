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

def main():
    ruta = os.path.join(os.path.dirname(__file__), "..", "data", "caudal_maule.csv")
    caudal = cargar_caudal(ruta)

if __name__ == "__main__":
    main()