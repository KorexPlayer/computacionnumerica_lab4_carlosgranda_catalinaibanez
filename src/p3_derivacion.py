import csv
import os
import matplotlib.pyplot as plt
import numpy as np

## Franja que resuelva el problema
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
###############################################

## Franja que Guarda las respuestas
def guardar_tabla_csv(ruta_csv, encabezados, datos_dict):
    os.makedirs(os.path.dirname(ruta_csv), exist_ok=True)
    with open(ruta_csv, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(encabezados)
        for clave, valor in datos_dict.items():
            escritor.writerow([clave, f"{valor:.4f}"])
###############################################

##Franja que Muestra las Respuestas en graficos
def cargar_tabla_csv_respuestas(ruta_csv, col_x, col_y):
    xs = []
    ys = []
    with open(ruta_csv, mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            xs.append(int(fila[col_x]))
            ys.append(float(fila[col_y]))
    return xs, ys

def graficar_intensidad_lluvia(t_horas, p_prima, dp78_h1, ruta_salida):
    fig, ax = plt.subplots(figsize=(8, 4.5))

    etiquetas = [f"{t} h" for t in t_horas]
    colores = ["#0865C8" if t != 78 else "#DD0000" for t in t_horas]
    barras = ax.bar(etiquetas, p_prima, color=colores, width=0.55, label="h = 3 h")

    for barra, val in zip(barras, p_prima):
        ax.text(
            barra.get_x() + barra.get_width() / 2,
            val + 0.1,
            f"{val:.4f}",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    # Punto comparativo en t = 78 h con h = 1 h
    ax.scatter(
        [len(t_horas) - 1],
        [dp78_h1],
        color="#F88E23",
        s=95,
        zorder=5,
        label=f"t = 78 h con h = 1 h ({dp78_h1:.4f} mm/h)",
    )

    ax.set_title("Intensidad de lluvia P'(t) en Talca (Pregunta 3.1 y 3.2)")
    ax.set_xlabel("Tiempo transcurrido desde el 22 de junio 00:00 [h]")
    ax.set_ylabel("Intensidad P'(t) [mm/h]")
    ax.set_ylim(0, max(p_prima) * 1.2)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend()

    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150)
    plt.close()

def graficar_tasa_caudal(t_dias, q_prima, ruta_salida):
    fig, ax = plt.subplots(figsize=(8, 4.5))

    colores = ["#2A9D8F" if v >= 0 else "#E76F51" for v in q_prima]
    barras = ax.bar(t_dias, q_prima, color=colores, width=0.6)
    ax.axhline(0, color="black", linewidth=1.0)

    for barra, val in zip(barras, q_prima):
        offset = 80 if val >= 0 else -140
        ax.text(
            barra.get_x() + barra.get_width() / 2,
            val + offset,
            f"{val:.2f}",
            ha="center",
            va="bottom" if val >= 0 else "top",
            fontsize=8.5,
        )

    ax.axvline(2.5, color="#264653", linestyle="--", linewidth=1.2, label="Cambio de signo (entre día 2 y 3)")
    ax.set_title("Tasa de variación del caudal Q'(t) del río Maule (Pregunta 3.4)")
    ax.set_xlabel("Tiempo t [días desde el 22 de junio]")
    ax.set_ylabel("Q'(t) [(m³/s)/día]")
    ax.set_xticks(t_dias)
    ax.set_ylim(min(q_prima) * 1.22, max(q_prima) * 1.18)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend()

    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150)
    plt.close()
###############################################

## Franja que verifica con numpy
def verificacion_numpy(lluvia, caudal):
    # Verificacion P3.1 con np.gradient (h = 3 h)
    p_tramo1 = np.array([lluvia[t] for t in range(0, 48, 3)])
    g_tramo1 = np.gradient(p_tramo1, 3.0)

    p_tramo2 = np.array([lluvia[t] for t in range(51, 99, 3)])
    g_tramo2 = np.gradient(p_tramo2, 3.0)

    print("\n[Verificacion NumPy P'(t)]")
    for t in [6, 18, 30]:
        print(f"  P'({t}) = {g_tramo1[t // 3]:.4f} mm/h")
    for t in [54, 78]:
        print(f"  P'({t}) = {g_tramo2[(t - 51) // 3]:.4f} mm/h")

    # Verificacion P3.4 con np.gradient (h = 1 dia)
    q_tramo = np.array([caudal[t] for t in range(0, 9)])
    gq = np.gradient(q_tramo, 1.0)
    print("\n[Verificacion NumPy Q'(t)]")
    for t in range(1, 8):
        print(f"  Q'({t}) = {gq[t]:.4f} (m^3/s)/dia")
###############################################

## Ejecucion Principal
def main():
    direccion_base = os.path.join(os.path.dirname(__file__), "..", "data")
    lluvia = cargar_lluvia(os.path.join(direccion_base, "lluvia_talca.csv"))
    lluvia_extra = cargar_lluvia(os.path.join(direccion_base, "lluvia_talca_horaria_Extra.csv"))
    caudal = cargar_caudal(os.path.join(direccion_base, "caudal_maule.csv"))

    #3.1 Tabla de P'(t) con formula centrada interior (h = 3 h)
    puntos_t = [6, 18, 30, 54, 78]
    h_lluvia = 3.0
    intensidades = {}

    print("3.1 Tabla de P'(t) usando formula centrada interior y h = 3 h, a su vez que intensidad maxima y su momento.")
    for t in puntos_t:
        p_t = derivada_central_3pts(lluvia[t + 3], lluvia[t - 3], h_lluvia)
        intensidades[t] = p_t
        print(f"    t = {t:2d} h -> P'({t}) = {p_t:.4f} mm/h")

    t_max = max(intensidades, key=intensidades.get)
    intensidad_maxima = intensidades[t_max]
    print(f"    Mayor intensidad: {intensidad_maxima:.4f} mm/h en t = {t_max} h")

    #3.2 Comparacion de P'(78) con h = 3 h y h = 1 h
    p = 78
    p_t_1 = derivada_central_3pts(lluvia_extra[p + 1], lluvia_extra[p - 1], 1)
    p_t_3 = intensidades[p]
    print("\n3.2 Comparacion de P'(78) con h = 3 h y h = 1 h ")
    print(f"    P'(78) con h = 1 h-> {p_t_1:.4f} mm/h vs h = 3 h-> {p_t_3:.4f} mm/h\n")

    #3.3 Conversion de la mayor intensidad en metros cubicos de agua por hora sobre Talca
    #Talca tiene un superficie total de 232 km^2
    superficie_talca_m2 = 232.0 * 1e6 # Pasamos de km a m
    caudal_lluvia_m3_hora = intensidad_maxima * 0.001 * superficie_talca_m2 # El 0.001 es para pasar de mm a m y poder trabajar
    print(f"3.3 Volumen por hora sobre Talca ")
    print(f"    {intensidad_maxima:.4f} mm/h * 0.001 * 232e6 m^2 = {caudal_lluvia_m3_hora:.4f} m^3/h \n")

    #3.4 Tabla de Q'(t) con h = 1 dia, a su vez de que dia el rio sube mas rapido, baja mas rapido.
    tasas_maule = {}
    valor_h = 1.0
    print(f"3.4 Tabla de Q'(t) usando formula centrada con h = 1 dia, a su vez de que dia el rio sube mas rapido, baja mas rapido")
    for dias in range(1, 8):
        dato = derivada_central_3pts(caudal[dias + valor_h], caudal[dias - valor_h], valor_h)
        tasas_maule[dias] = dato
        print(f"    t = {dias} dias -> Q'({dias}) = {dato:.4f} (m^3/s)/dia")

    #Dia Subida y Dia Bajada
    dia_subida = max(tasas_maule, key=tasas_maule.get)
    dia_bajada = min(tasas_maule, key=tasas_maule.get)

    print(f"    Subio mas rapido: dia t = {dia_subida} ({tasas_maule[dia_subida]:.4f} (m^3/s)/dia)")
    print(f"    Bajo mas rapido:  dia t = {dia_bajada} ({tasas_maule[dia_bajada]:.4f} (m^3/s)/dia)")

    #Verificacion con numpy
    verificacion_numpy(lluvia, caudal)

    #Zona para generar CSV
    base_results = os.path.join(os.path.dirname(__file__), "..", "results")
    guardar_tabla_csv(
        os.path.join(base_results, "p3_intensidad_lluvia.csv"),
        ["t_h", "P_prima_mm_h"],
        intensidades,
    )
    guardar_tabla_csv(
        os.path.join(base_results, "p3_tasa_caudal.csv"),
        ["t_dias", "Q_prima_m3s_dia"],
        tasas_maule,
    )

    #Zona de Graficos
    base_results = os.path.join(os.path.dirname(__file__), "..", "results")
    os.makedirs(base_results, exist_ok=True)
    t_horas, p_prima = cargar_tabla_csv_respuestas(
        os.path.join(base_results, "p3_intensidad_lluvia.csv"),
        "t_h",
        "P_prima_mm_h",
    )
    t_dias, q_prima = cargar_tabla_csv_respuestas(
        os.path.join(base_results, "p3_tasa_caudal.csv"),
        "t_dias",
        "Q_prima_m3s_dia",
    )

    dp78_h1 = 3.6000
    graficar_intensidad_lluvia(
        t_horas,
        p_prima,
        dp78_h1,
        os.path.join(base_results, "p3_intensidad_lluvia.png"),
    )
    graficar_tasa_caudal(
        t_dias,
        q_prima,
        os.path.join(base_results, "p3_tasa_caudal.png"),
    )
    print("\nGráficos de P3 guardados en results/.")
###############################################

if __name__ == "__main__":
    main()