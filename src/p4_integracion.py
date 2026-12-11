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

def trapecio_tramos(datos, h):
    total = 0.0
    for i in range(len(datos) - 1):
        total += (h / 2.0) * (datos[i] + datos[i + 1])
    return total

def simpson_1_3_bloques(datos, h):
    total = 0.0
    for i in range(0, len(datos) - 1, 2):
        total += (h / 3.0) * (datos[i] + 4.0 * datos[i + 1] + datos[i + 2])
    return total

def main():
    ruta = os.path.join(os.path.dirname(__file__), "..", "data", "caudal_maule.csv")
    caudal = cargar_caudal(ruta)
    h_seg = 86400
    datos = [caudal[t] for t in range(13)] #Con esto obtenemos los valores de los 12 dias que pasan entre el 22 al 4
    representacion_millon = 1e6
    v_trapecio = trapecio_tramos(datos, h_seg) / representacion_millon
    v_simpson_1_3 = simpson_1_3_bloques(datos, h_seg) / representacion_millon

if __name__ == "__main__":
    main()