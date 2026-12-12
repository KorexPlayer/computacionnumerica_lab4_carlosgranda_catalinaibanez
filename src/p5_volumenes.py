import csv
import os
import matplotlib.pyplot as plt
import numpy as np

## Franja que carga los datos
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
###############################################

## Franja que carga los datos pero en un formato que entienda la funcion de graficar, es decir por columnas separadas.
def cargar_lluvia_grafico(ruta_csv):
    ts = []
    ps = []
    with open(ruta_csv, mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            valor = fila["P_mm"].strip()
            if valor != "":
                ts.append(int(fila["t_h"]))
                ps.append(float(valor))
    return ts, ps
###############################################

## Franaja par graficar los datos respectivos
def graficar_p5(ts, ps, p48_est, p48_real, p24, p72, ruta_salida_acum, ruta_salida_diaria):
    # Imagen 1: Curva acumulada P(t) y comparacion en t = 48 h
    fig1, ax1 = plt.subplots(figsize=(7.5, 4.6))
    ax1.plot(ts, ps, color="#457B9D", linewidth=2, marker="o", markersize=3.5, label="Registro P(t)")
    ax1.scatter([48], [p48_est], color="#E76F51", s=70, marker="o", zorder=5, label=f"P(48) estimado = {p48_est:.2f} mm")
    ax1.scatter([48], [p48_real], color="#2A9D8F", s=70, marker="*", zorder=5, label=f"P(48) real = {p48_real:.2f} mm")
    ax1.set_title("Lluvia acumulada en Talca P(t) (Pregunta 5)")
    ax1.set_xlabel("Tiempo t [h]")
    ax1.set_ylabel("Lluvia acumulada [mm]")
    ax1.grid(True, linestyle="--", alpha=0.4)
    ax1.legend(fontsize=8.5)

    plt.tight_layout()
    plt.savefig(ruta_salida_acum, dpi=150)
    plt.close(fig1)

    # Imagen 2: Lluvia diaria del 23 y 24 de junio (estimada vs real)
    fig2, ax2 = plt.subplots(figsize=(7.5, 4.6))
    dias = ["23 de junio\n(t: 24 -> 48 h)", "24 de junio\n(t: 48 -> 72 h)"]
    lluvia_est = [p48_est - p24, p72 - p48_est]
    lluvia_real = [p48_real - p24, p72 - p48_real]

    x = [0, 1]
    ancho = 0.34
    b1 = ax2.bar([i - ancho / 2 for i in x], lluvia_est, width=ancho, color="#E76F51", label="Con P(48) estimado")
    b2 = ax2.bar([i + ancho / 2 for i in x], lluvia_real, width=ancho, color="#2A9D8F", label="Con P(48) real")

    for barra in b1:
        v = barra.get_height()
        ax2.text(barra.get_x() + barra.get_width() / 2, v + 0.5, f"{v:.4f}", ha="center", va="bottom", fontsize=8.5)
    for barra in b2:
        v = barra.get_height()
        ax2.text(barra.get_x() + barra.get_width() / 2, v + 0.5, f"{v:.4f}", ha="center", va="bottom", fontsize=8.5)

    ax2.set_title("Lluvia diaria: P(48) estimado vs real (Pregunta 5.2)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(dias)
    ax2.set_ylabel("Lluvia del día [mm]")
    ax2.set_ylim(0, max(lluvia_est + lluvia_real) * 1.2)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.legend(fontsize=8.5)

    plt.tight_layout()
    plt.savefig(ruta_salida_diaria, dpi=150)
    plt.close(fig2)
###############################################

## Franja que verifica con numpy
def verificacion_numpy(lluvia):
    p48_arr = np.array([82.9100, 82.4000])  # [estimado, real]
    lluvia_23_np = p48_arr - lluvia[24]
    lluvia_24_np = lluvia[72] - p48_arr

    print("\n[Verificacion NumPy P5.2]")
    print(f"  23 jun (est, real): {np.round(lluvia_23_np, 4)} | diff: {np.diff(lluvia_23_np)[0]:.4f} mm")
    print(f"  24 jun (est, real): {np.round(lluvia_24_np, 4)} | diff: {np.diff(lluvia_24_np)[0]:.4f} mm")
###############################################

## Ejecucion Principal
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

    #Verificacion usando numpy
    verificacion_numpy(lluvia)

    #Zona de Grafico
    base_dir = os.path.dirname(__file__)
    ruta_csv = os.path.join(base_dir, "..", "data", "lluvia_talca.csv")
    base_results = os.path.join(base_dir, "..", "results")
    os.makedirs(base_results, exist_ok=True)
    ts, ps = cargar_lluvia_grafico(ruta_csv)
    datos = dict(zip(ts, ps))
    graficar_p5(
        ts,
        ps,
        p48_est=82.9100,
        p48_real=82.4000,
        p24=datos[24],
        p72=datos[72],
        ruta_salida_acum=os.path.join(base_results, "p5_lluvia_acumulada.png"),
        ruta_salida_diaria=os.path.join(base_results, "p5_lluvia_diaria.png")
    )
    print("\nGráfico de P5 guardado en results/.")
###############################################
if __name__ == "__main__":
    main()