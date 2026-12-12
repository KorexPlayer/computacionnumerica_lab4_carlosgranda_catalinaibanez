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
        total += (h / 2.0) * (datos[i] + datos[i + 1]) # h/2 * [f(x_0) + f(x_1)]
    return total

def simpson_1_3_bloques(datos, h):
    total = 0.0
    for i in range(0, len(datos) - 1, 2):
        total += (h / 3.0) * (datos[i] + 4.0 * datos[i + 1] + datos[i + 2]) # h/3 * [f(x_0) + 4*f(x_1) + f(x_2)]
    return total

def simpson_3_8_bloques(datos, h):
    total = 0.0
    for i in range(0, len(datos) - 1, 3):
        total += ((3.0*h)/8.0) * (datos[i] + 3.0 * datos[i + 1] + 3.0 * datos[i + 2] + datos[i + 3]) # 3h/8 * [f(x_0) + 3*f(x_1) + 3*f(x_2) + f(x_3)]
    return total

def newton_cotes(datos, h):
    total = 0.0
    for i in range(0, len(datos) - 1, 4):
        total += ((2.0*h)/45.0) * (7.0 * datos[i] + 32.0 * datos[i + 1] + 12.0 * datos[i + 2] + 32.0 * datos[i + 3] + 7.0 * datos[i + 4])

def main():
    ruta = os.path.join(os.path.dirname(__file__), "..", "data", "caudal_maule.csv")
    caudal = cargar_caudal(ruta)
    h_seg = 86400
    datos = [caudal[t] for t in range(13)] #Con esto obtenemos los valores de los 12 dias que pasan entre el 22 al 4
    representacion_millon = 1e6
    v_trapecio = trapecio_tramos(datos, h_seg) / representacion_millon
    v_simpson_1_3 = simpson_1_3_bloques(datos, h_seg) / representacion_millon
    v_simpson_3_8 = simpson_3_8_bloques(datos, h_seg) / representacion_millon
    v_newton_cotes = newton_cotes(datos, h_seg) / representacion_millon
    print(f"""
============ Pregunta 4: Aproximacion por metodos ============
1. Trapecio (12 tramos):            {v_trapecio:.4f} Mm^3
2. Simpson 1/3 (6 bloques):         {v_simpson_1_3:.4f} Mm^3
3. Simpson 3/8 (4 bloques):         {v_simpson_3_8:.4f} Mm^3
4. Newton-Cotes n=4 (3 bloques):    {v_newton_cotes:.4f} Mm^3
""")

if __name__ == "__main__":
    main()