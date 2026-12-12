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

def guardar_tabla_csv(ruta_csv, encabezados, datos_dict):
    os.makedirs(os.path.dirname(ruta_csv), exist_ok=True)
    with open(ruta_csv, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(encabezados)
        for clave, valor in datos_dict.items():
            escritor.writerow([clave, f"{valor:.4f}"])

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
    print(f"""
3.2 Comparacion de P'(78) con h = 3 h y h = 1 h 
    P'(78) con h = 1 h-> {p_t_1:.4f} mm/h vs h = 3 h-> {p_t_3:.4f} mm/h
""")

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

if __name__ == "__main__":
    main()