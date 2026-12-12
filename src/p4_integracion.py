import csv
import os
import matplotlib.pyplot as plt
import numpy as np
## Franja que se dedica a resolver el problema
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
    proceso = []
    for i in range(len(datos) - 1):
        resultado = (h / 2.0) * (datos[i] + datos[i + 1]) # h/2 * [f(x_0) + f(x_1)]
        proceso.append(resultado)
        total += resultado 

    return total, proceso

def simpson_1_3_bloques(datos, h):
    total = 0.0
    proceso = []
    for i in range(0, len(datos) - 1, 2):
        resultado = (h / 3.0) * (datos[i] + 4.0 * datos[i + 1] + datos[i + 2]) # h/3 * [f(x_0) + 4*f(x_1) + f(x_2)]
        proceso.append(resultado)
        total +=  resultado
    return total, proceso

def simpson_3_8_bloques(datos, h):
    total = 0.0
    proceso = []
    for i in range(0, len(datos) - 1, 3):
        resultado = ((3.0*h)/8.0) * (datos[i] + 3.0 * datos[i + 1] + 3.0 * datos[i + 2] + datos[i + 3]) # 3h/8 * [f(x_0) + 3*f(x_1) + 3*f(x_2) + f(x_3)]
        proceso.append(resultado)
        total +=  resultado
    return total, proceso

def newton_cotes(datos, h):
    total = 0.0
    proceso = []
    for i in range(0, len(datos) - 1, 4):
        resultado = ((2.0*h)/45.0) * (7.0 * datos[i] + 32.0 * datos[i + 1] + 12.0 * datos[i + 2] + 32.0 * datos[i + 3] + 7.0 * datos[i + 4]) # 2h/45 * [7f(x_0) + 32f(x_1) + 12f(x_2) + 32f(x_3) + 7f(x_4)]
        proceso.append(resultado)
        total += resultado
    return total, proceso
###############################################

## Franja que verifica con Numpy
def verificacion_numpy(datos, h_seg):
    qs_np = np.array(datos, dtype=float)  # datos = [caudal[t] for t in range(13)]
    trap_fn = getattr(np, "trapezoid", getattr(np, "trapz", None))

    v_trap_np = trap_fn(qs_np, dx=h_seg) / 1e6

    w_s13 = np.array([1, 4, 2, 4, 2, 4, 2, 4, 2, 4, 2, 4, 1], dtype=float)
    v_s13_np = (h_seg / 3.0) * np.dot(w_s13, qs_np) / 1e6

    w_s38 = np.array([1, 3, 3, 2, 3, 3, 2, 3, 3, 2, 3, 3, 1], dtype=float)
    v_s38_np = (3.0 * h_seg / 8.0) * np.dot(w_s38, qs_np) / 1e6

    w_boole = np.array([7, 32, 12, 32, 14, 32, 12, 32, 14, 32, 12, 32, 7], dtype=float)
    v_boole_np = (2.0 * h_seg / 45.0) * np.dot(w_boole, qs_np) / 1e6

    print("\n[Verificacion NumPy P4]")
    print(f"  Trapecio:        {v_trap_np:.4f} Mm^3")
    print(f"  Simpson 1/3:     {v_s13_np:.4f} Mm^3")
    print(f"  Simpson 3/8:     {v_s38_np:.4f} Mm^3")
    print(f"  Newton-Cotes n4: {v_boole_np:.4f} Mm^3")
###############################################

## Franja que muestra los graficos de los resultados
def acumulado_mm3(valores_m3):
    acum = []
    suma = 0.0
    for v in valores_m3:
        suma += v / 1e6
        acum.append(suma)
    return acum


def graficar_acumulado_por_bloques(
    proceso_trap,
    proceso_s13,
    proceso_s38,
    proceso_nc,
    ruta_salida
):
    """
    Recibe las listas 'proceso' (en m^3) devueltas por las 4 funciones de
    p4_integracion.py y grafica el volumen acumulado en Mm^3.
    """
    fig, ax = plt.subplots(figsize=(8.5, 4.8))

    t_trap = [1 * (i + 1) for i in range(len(proceso_trap))]
    t_s13 = [2 * (i + 1) for i in range(len(proceso_s13))]
    t_s38 = [3 * (i + 1) for i in range(len(proceso_s38))]
    t_nc = [4 * (i + 1) for i in range(len(proceso_nc))]

    ax.plot(t_trap, acumulado_mm3(proceso_trap), marker="o", label="Trapecio (12 tramos)")
    ax.plot(t_s13, acumulado_mm3(proceso_s13), marker="s", label="Simpson 1/3 (6 bloques)")
    ax.plot(t_s38, acumulado_mm3(proceso_s38), marker="^", label="Simpson 3/8 (4 bloques)")
    ax.plot(t_nc, acumulado_mm3(proceso_nc), marker="D", label="Newton-Cotes n=4 (3 bloques)")

    ax.set_title("Volumen acumulado evacuado por el río Maule (Pregunta 4)")
    ax.set_xlabel("Tiempo t [días desde el 22 de junio]")
    ax.set_ylabel("Volumen acumulado [Mm³]")
    ax.set_xticks(range(0, 13))
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend()

    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150)
    plt.close(fig)


def graficar_comparacion_totales(
    total_trap_m3,
    total_s13_m3,
    total_s38_m3,
    total_nc_m3,
    volumen_base_mm3,
    capacidad_colbun_mm3,
    ruta_salida_totales,
    ruta_salida_colbun
):
    totales_mm3 = [
        total_trap_m3,
        total_s13_m3 ,
        total_s38_m3 ,
        total_nc_m3
    ]

    # Imagen 1: Comparacion de las 4 reglas
    fig1, ax1 = plt.subplots(figsize=(7.5, 4.5))
    metodos = ["Trapecio", "Simpson 1/3", "Simpson 3/8", "Newton-Cotes n=4"]
    barras1 = ax1.bar(metodos, totales_mm3, color=["#8D99AE", "#2A9D8F", "#264653", "#E9C46A"], width=0.55)
    for b, v in zip(barras1, totales_mm3):
        ax1.text(b.get_x() + b.get_width() / 2, v + 15, f"{v:.2f}", ha="center", va="bottom", fontsize=8.5)
    ax1.set_title("Volumen total según regla (t = 0 a 12)")
    ax1.set_ylabel("Volumen [Mm³]")
    ax1.set_ylim(2500, max(totales_mm3) * 1.04)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()
    plt.savefig(ruta_salida_totales, dpi=150)
    plt.close(fig1)

    # Imagen 2: Exceso sobre caudal base vs Embalse Colbun
    fig2, ax2 = plt.subplots(figsize=(7.5, 4.5))
    exceso_mm3 = totales_mm3[1] - volumen_base_mm3
    etiquetas2 = ["Exceso temporal\n(Simpson 1/3 - Base)", "Capacidad\nEmbalse Colbún"]
    valores2 = [exceso_mm3, capacidad_colbun_mm3]
    barras2 = ax2.bar(etiquetas2, valores2, color=["#E76F51", "#457B9D"], width=0.45)
    for b, v in zip(barras2, valores2):
        ax2.text(b.get_x() + b.get_width() / 2, v + 40, f"{v:.2f} Mm³", ha="center", va="bottom", fontsize=9)
    pct = (exceso_mm3 / capacidad_colbun_mm3) * 100.0
    ax2.set_title(f"Exceso vs Embalse Colbún ({pct:.2f} %)")
    ax2.set_ylabel("Volumen [Mm³]")
    ax2.set_ylim(0, max(valores2) * 1.18)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()
    plt.savefig(ruta_salida_colbun, dpi=150)
    plt.close(fig2)
###############################################

##Franja de ejecucion principal
def main():
    base_dir = os.path.dirname(__file__)
    caudal = cargar_caudal(os.path.join(base_dir, "..", "data", "caudal_maule.csv"))
    h_seg = 86400.0
    datos = [caudal[t] for t in range(13)]
    representacion_millon = 1e6

    v_trapecio, lista_trapecio = trapecio_tramos(datos, h_seg)
    v_trapecio = v_trapecio  / representacion_millon

    v_simpson_1_3, lista_simpson_1_3= simpson_1_3_bloques(datos, h_seg)
    v_simpson_1_3 = v_simpson_1_3  / representacion_millon

    v_simpson_3_8, lista_simpson_3_8 = simpson_3_8_bloques(datos, h_seg)
    v_simpson_3_8 = v_simpson_3_8  / representacion_millon

    v_newton_cotes, lista_newton_cotes = newton_cotes(datos, h_seg)
    v_newton_cotes = v_newton_cotes  / representacion_millon

    print(f"""
============ Pregunta 4: Aproximacion por metodos ============
1. Trapecio (12 tramos):            {v_trapecio:.4f} Mm^3
2. Simpson 1/3 (6 bloques):         {v_simpson_1_3:.4f} Mm^3
3. Simpson 3/8 (4 bloques):         {v_simpson_3_8:.4f} Mm^3
4. Newton-Cotes n=4 (3 bloques):    {v_newton_cotes:.4f} Mm^3
""")
    # Para responder la pregunta 4 inciso 5 tenemos que:
    #volumen caudal del rio sin temporal = 268.15 m^3/s, t = 12 dias, dia = 86400 s
    #capacidad de embalse colbun = 1.544 Mm^3
    v_base_Mm3 = (268.15 * (12 * h_seg)) / representacion_millon
    exceso_Mm3 = v_simpson_1_3 - v_base_Mm3
    capacidad_colbun = 1544.0
    porcentaje_colbun = (exceso_Mm3 / capacidad_colbun) * 100.0

    print(f"""
============ Pregunta 4.5: Comparacion con el embalse colbun ============
Volumen base (sin temporal): {v_base_Mm3:.4f} Mm^3
Exceso (Simpson 1/3):        {exceso_Mm3:.4f} Mm^3
Porcentaje de Colbun:        {porcentaje_colbun:.4f} %
""")

    #Verificacion con Numpy
    verificacion_numpy(datos, h_seg)

    #zona de Graficos
    base_results = os.path.join(base_dir, "..", "results")
    os.makedirs(base_results, exist_ok=True) 

    graficar_acumulado_por_bloques(
        lista_trapecio,
        lista_simpson_1_3,
        lista_simpson_3_8,
        lista_newton_cotes,
        os.path.join(base_results, "p4_volumen_acumulado.png")
    )
    graficar_comparacion_totales(
        v_trapecio,
        v_simpson_1_3,
        v_simpson_3_8,
        v_newton_cotes,
        volumen_base_mm3=(268.15 * 12.0 * h_seg) / 1e6,
        capacidad_colbun_mm3=1544.0,
        ruta_salida_totales=os.path.join(base_results, "p4_comparacion_totales.png"),
        ruta_salida_colbun=os.path.join(base_results, "p4_comparacion_colbun.png")
    )
    print("\nGráficos de P4 guardados en results/.")
###############################################
if __name__ == "__main__":
    main()