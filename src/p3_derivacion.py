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

def derivada_central_3pts(f_mas, f_menos, h):
    return (f_mas - f_menos) / (2.0 * h)

def main():
    direccion_base = os.path.join(os.path.dirname(__file__), "..", "data")
    lluvia = cargar_lluvia(os.path.join(direccion_base, "lluvia_talca.csv"))
    caudal = cargar_caudal(os.path.join(direccion_base, "caudal_maule.csv"))

    #3.1 Tabla de P'(t) con formula centrada interior (h = 3)
    puntos_t = [6, 18, 30, 54, 78]
    h_lluvia = 3.0
    intensidades = {}

    print("Tabla de P'(t)")
    for t in puntos_t:
        p_t = derivada_central_3pts(lluvia[t + 3], lluvia[t - 3], h_lluvia)
        intensidades[t] = p_t
        print(f"t = {t:2d} h -> P'({t}) = {p_t:.4f} mm/h")

    t_max = max(intensidades, key=intensidades.get)
    intensidad_maxima = intensidades[t_max]
    print(f"Mayor intensidad: {intensidad_maxima:.4f} mm/h en t = {t_max} h")