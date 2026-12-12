import csv
import os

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
    ruta = os.path.join(os.path.dirname(__file__), "..", "data", "lluvia_talca.csv")
    lluvia = cargar_lluvia(ruta)

    #5.1 Volumen total de agua sobre Talca y cantidad de piscinas
    p_96 = lluvia[96]
    superficie_talca_m2 = 232.0 * 1e6
    volumen_m3_sobre_talca = p_96 * 0.001 * superficie_talca_m2
    cant_piscinas = volumen_m3_sobre_talca / 2500.0

    print("5.1 Volumen total de agua sobre Talca y cantidad de piscinas")
    print(f"    P(96) = {p_96:.4f} mm")
    print(f"    Volumen total: {volumen_m3_sobre_talca:.4f} m^3 ({volumen_m3_sobre_talca / 1e6:.4f} Mm^3)")
    print(f"    Piscinas olimpicas (2500 m^3): {cant_piscinas:.4f} piscinas\n")

    # 5.2 Lluvia del 23 y 24 de junio con P(48) estimado (82.91 mm) y real (82.4 mm)
    p24 = lluvia[24]
    p72 = lluvia[72]
    p48_est = 82.9100
    p48_real = 82.4000

    lluvia_23_est = p48_est - p24
    lluvia_24_est = p72 - p48_est

    lluvia_23_real = p48_real - p24
    lluvia_24_real = p72 - p48_real

    print(f"""5.2 Lluvia diaria 23 y 24 de junio
    Con P(48) estimado ({p48_est:.4f} mm):
      23 de junio: {lluvia_23_est:.4f} mm | 24 de junio: {lluvia_24_est:.4f} mm
    Con P(48) real ({p48_real:.4f} mm):
      23 de junio: {lluvia_23_real:.4f} mm | 24 de junio: {lluvia_24_real:.4f} mm
    Cambio (real - estimado):
      23 de junio: {lluvia_23_real - lluvia_23_est:.4f} mm | 24 de junio: {lluvia_24_real - lluvia_24_est:.4f} mm""")

if __name__ == "__main__":
    main()