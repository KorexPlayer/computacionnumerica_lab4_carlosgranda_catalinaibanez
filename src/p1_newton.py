# Interpolación de Newton
# tenemos que recuperar los datos perdidos

import csv
import matplotlib.pyplot as plt

# 1. Leemos la tabla del csv
tiempos_horas = []
lluvia_acumulada_mm = []

with open("data/lluvia_talca.csv") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        if fila["P_mm"] == "":
            continue  #tenemos uno que falta por ende lo saltamos
        tiempos_horas.append(float(fila["t_h"]))
        lluvia_acumulada_mm.append(float(fila["P_mm"]))

print("Datos leídos:", len(tiempos_horas))

# Elijo 5 nodos cualquiera
nodos_elegidos = [39, 42, 45, 51, 54]

nodos_t = []
nodos_P = []

for i in range(len(tiempos_horas)):
    if tiempos_horas[i] in nodos_elegidos:
        nodos_t.append(tiempos_horas[i])
        nodos_P.append(lluvia_acumulada_mm[i])

print("Nodos t:", nodos_t)
print("Valores P:", nodos_P)


# aqui tenemos las diferencias divididas
orden_1 = []

for i in range(len(nodos_t) - 1):
    resta_arriba = nodos_P[i + 1] - nodos_P[i]
    resta_abajo = nodos_t[i + 1] - nodos_t[i]
    diferencia = resta_arriba / resta_abajo
    orden_1.append(diferencia)

print("Orden 1:")
for valor in orden_1:
    print(f"  {valor:.4f}")


# Diferencias divididas de orden 2
orden_2 = []
#aqui tuvimos que usar a orden_1 en vez de los nodos
for i in range(len(orden_1) - 1):
    resta_arriba = orden_1[i + 1] - orden_1[i]
    resta_abajo = nodos_t[i + 2] - nodos_t[i]
    diferencia = resta_arriba / resta_abajo
    orden_2.append(diferencia)

print("Orden 2:")
for valor in orden_2:
    print(f"  {valor:.4f}")
orden_2 = []

for i in range(len(orden_1) - 1):
    resta_arriba = orden_1[i + 1] - orden_1[i]
    resta_abajo = nodos_t[i + 2] - nodos_t[i]
    diferencia = resta_arriba / resta_abajo
    orden_2.append(diferencia)

print("Orden 2:")
for valor in orden_2:
    print(f"  {valor:.4f}")

#aqui seguimos el mismo patron pero usando las ordenes en vez de los nodos

# diferencias divididas de orden 3
orden_3 = []

for i in range(len(orden_2) - 1):
    resta_arriba = orden_2[i + 1] - orden_2[i]
    resta_abajo = nodos_t[i + 3] - nodos_t[i]
    diferencia = resta_arriba / resta_abajo
    orden_3.append(diferencia)

print("Orden 3:")
for valor in orden_3:
    print(f"  {valor:.4f}")

# diferencia dividida de orden 4, en esta es una solamente
orden_4 = []

for i in range(len(orden_3) - 1):
    resta_arriba = orden_3[i + 1] - orden_3[i]
    resta_abajo = nodos_t[i + 4] - nodos_t[i]
    diferencia = resta_arriba / resta_abajo
    orden_4.append(diferencia)

print("Orden 4:")
for valor in orden_4:
    print(f"  {valor:.4f}")

# newton regresiva
t_buscada = 48

# el ultimo valor de cada orden
numerito_b0 = nodos_P[4]
numerito_b1 = orden_1[3]
numerito_b2 = orden_2[2]
numerito_b3 = orden_3[1]
numerito_b4 = orden_4[0]

# Cada término multiplica por un paréntesis más
termino_b0 = numerito_b0
termino_b1 = numerito_b1 * (t_buscada - nodos_t[4])
termino_b2 = numerito_b2 * (t_buscada - nodos_t[4]) * (t_buscada - nodos_t[3])
termino_b3 = numerito_b3 * (t_buscada - nodos_t[4]) * (t_buscada - nodos_t[3]) * (t_buscada - nodos_t[2])
termino_b4 = numerito_b4 * (t_buscada - nodos_t[4]) * (t_buscada - nodos_t[3]) * (t_buscada - nodos_t[2]) * (t_buscada - nodos_t[1])

P48_regresiva = termino_b0 + termino_b1 + termino_b2 + termino_b3 + termino_b4

print("P1.2 - Newton regresiva en t = 48:")
print(f"  término b0: {termino_b0:.4f}")
print(f"  término b1: {termino_b1:.4f}")
print(f"  término b2: {termino_b2:.4f}")
print(f"  término b3: {termino_b3:.4f}")
print(f"  término b4: {termino_b4:.4f}")
print(f"  P(48) ≈ {P48_regresiva:.4f} mm")

# newton progresiva
# coeficientes
numerito_b0_progresiva = nodos_P[0]
numerito_b1_progresiva = orden_1[0]
numerito_b2_progresiva = orden_2[0]
numerito_b3_progresiva = orden_3[0]
numerito_b4_progresiva = orden_4[0]

# Ahora los paréntesis parten desde x0 hacia adelante
termino_b0_progresiva = numerito_b0_progresiva
termino_b1_progresiva = numerito_b1_progresiva * (t_buscada - nodos_t[0])
termino_b2_progresiva = numerito_b2_progresiva * (t_buscada - nodos_t[0]) * (t_buscada - nodos_t[1])
termino_b3_progresiva = numerito_b3_progresiva * (t_buscada - nodos_t[0]) * (t_buscada - nodos_t[1]) * (t_buscada - nodos_t[2])
termino_b4_progresiva = numerito_b4_progresiva * (t_buscada - nodos_t[0]) * (t_buscada - nodos_t[1]) * (t_buscada - nodos_t[2]) * (t_buscada - nodos_t[3])

P48_progresiva = termino_b0_progresiva + termino_b1_progresiva + termino_b2_progresiva + termino_b3_progresiva + termino_b4_progresiva

print("P1.2 - Newton progresiva en t = 48:")
print(f"  término b0: {termino_b0_progresiva:.4f}")
print(f"  término b1: {termino_b1_progresiva:.4f}")
print(f"  término b2: {termino_b2_progresiva:.4f}")
print(f"  término b3: {termino_b3_progresiva:.4f}")
print(f"  término b4: {termino_b4_progresiva:.4f}")
print(f"  P(48) ≈ {P48_progresiva:.4f} mm")

diferencia_entre_formulas = abs(P48_regresiva - P48_progresiva)
print(f"Diferencia entre regresiva y progresiva: {diferencia_entre_formulas:.10f} mm")


# agregamos el nodo t = 57 para estimar el error
t_nuevo = 57

# Buscamos P(57) en los datos del CSV
for i in range(len(tiempos_horas)):
    if tiempos_horas[i] == t_nuevo:
        P_nuevo = lluvia_acumulada_mm[i]

# Solo calculamos como tal la diagonal nueva
nueva_orden_1 = (P_nuevo - nodos_P[4]) / (t_nuevo - nodos_t[4])
nueva_orden_2 = (nueva_orden_1 - orden_1[3]) / (t_nuevo - nodos_t[3])
nueva_orden_3 = (nueva_orden_2 - orden_2[2]) / (t_nuevo - nodos_t[2])
nueva_orden_4 = (nueva_orden_3 - orden_3[1]) / (t_nuevo - nodos_t[1])
numerito_b5 = (nueva_orden_4 - orden_4[0]) / (t_nuevo - nodos_t[0])

error_estimado = numerito_b5 * (t_buscada - nodos_t[0]) * (t_buscada - nodos_t[1]) * (t_buscada - nodos_t[2]) * (t_buscada - nodos_t[3]) * (t_buscada - nodos_t[4])

print("P1.3 - Agregando el nodo t = 57:")
print(f"  P(57) = {P_nuevo:.4f} mm")
print(f"  nueva orden 1: {nueva_orden_1:.4f}")
print(f"  nueva orden 2: {nueva_orden_2:.4f}")
print(f"  nueva orden 3: {nueva_orden_3:.4f}")
print(f"  nueva orden 4: {nueva_orden_4:.4f}")
print(f"  numerito b5 (orden 5): {numerito_b5:.6f}")
print(f"  Error estimado en P(48): {error_estimado:.4f} mm")

# comparamos con el valor real
P48_real = 82.4

error_real_con_signo = P48_real - P48_regresiva
error_absoluto = abs(error_real_con_signo)
error_relativo = error_absoluto / P48_real

print("P1.4 - Comparación con el valor real:")
print(f"  P(48) real:       {P48_real:.4f} mm")
print(f"  P(48) estimado:   {P48_regresiva:.4f} mm")
print(f"  Error real (real - estimado): {error_real_con_signo:.4f} mm")
print(f"  Error absoluto:   {error_absoluto:.4f} mm")
print(f"  Error relativo:   {error_relativo:.4f} ({error_relativo * 100:.2f} %)")
print(f"  Error estimado P1.3: {error_estimado:.4f} mm")

# Guardamos la tabla de diferencias divididas en results/
with open("results/p1_tabla_diferencias_divididas.csv", "w", newline="") as archivo_salida:
    escritor = csv.writer(archivo_salida)
    escritor.writerow(["k", "t_h", "P_mm", "orden_1", "orden_2", "orden_3", "orden_4"])

    for k in range(len(nodos_t)):
        filita = [k, nodos_t[k], nodos_P[k]]
        for lista_del_orden in [orden_1, orden_2, orden_3, orden_4]:
            if k < len(lista_del_orden):
                filita.append(round(lista_del_orden[k], 4))
            else:
                filita.append("")
        escritor.writerow(filita)

print("Tabla guardada en results/p1_tabla_diferencias_divididas.csv")# 12. Gráfico de la interpolación de Newton
# Datos reales que vamos a mostrar (de las 30 h a las 66 h)
horas_para_mostrar = []
lluvia_para_mostrar = []

for i in range(len(tiempos_horas)):
    if tiempos_horas[i] >= 30 and tiempos_horas[i] <= 66:
        horas_para_mostrar.append(tiempos_horas[i])
        lluvia_para_mostrar.append(lluvia_acumulada_mm[i])

# Puntitos de la curva de Newton entre t = 39 y t = 54 (cada 0.1 horas)
# Usamos la misma fórmula regresiva de la P1.2, pero con muchos valores de t
t_curva = []
P_curva = []
t_actual = 39

while t_actual <= 54:
    valor_en_t = (numerito_b0
                  + numerito_b1 * (t_actual - nodos_t[4])
                  + numerito_b2 * (t_actual - nodos_t[4]) * (t_actual - nodos_t[3])
                  + numerito_b3 * (t_actual - nodos_t[4]) * (t_actual - nodos_t[3]) * (t_actual - nodos_t[2])
                  + numerito_b4 * (t_actual - nodos_t[4]) * (t_actual - nodos_t[3]) * (t_actual - nodos_t[2]) * (t_actual - nodos_t[1]))
    t_curva.append(t_actual)
    P_curva.append(valor_en_t)
    t_actual = t_actual + 0.1

# Dibujamos todo
plt.figure(figsize=(9, 5))
plt.plot(horas_para_mostrar, lluvia_para_mostrar, "o", color="gray", label="Lluvia acumulada (Tabla 1)")
plt.plot(nodos_t, nodos_P, "o", color="tab:blue", markersize=9, label="Nodos usados {39, 42, 45, 51, 54}")
plt.plot(t_curva, P_curva, color="tab:blue", label="Polinomio de Newton grado 4")
plt.plot(48, P48_regresiva, "*", color="tab:orange", markersize=15, label=f"P(48) estimado: {P48_regresiva:.2f} mm")
plt.plot(48, P48_real, "X", color="tab:red", markersize=11, label=f"P(48) real: {P48_real:.2f} mm")

plt.xlabel("t [horas desde el 22 de junio a las 00:00]")
plt.ylabel("P(t) [mm]")
plt.title("Reconstrucción del dato perdido P(48) con Newton")
plt.legend()
plt.grid(True)

plt.savefig("results/p1_interpolacion_newton.png", dpi=150)
print("Gráfico guardado en results/p1_interpolacion_newton.png")# 12. Gráfico de la interpolación de Newton
# Datos reales que vamos a mostrar (de las 30 h a las 66 h)
horas_para_mostrar = []
lluvia_para_mostrar = []

for i in range(len(tiempos_horas)):
    if tiempos_horas[i] >= 30 and tiempos_horas[i] <= 66:
        horas_para_mostrar.append(tiempos_horas[i])
        lluvia_para_mostrar.append(lluvia_acumulada_mm[i])

# Puntitos de la curva de Newton entre t = 39 y t = 54 (cada 0.1 horas)
# Usamos la misma fórmula regresiva de la P1.2, pero con muchos valores de t
t_curva = []
P_curva = []
t_actual = 39

while t_actual <= 54:
    valor_en_t = (numerito_b0
                  + numerito_b1 * (t_actual - nodos_t[4])
                  + numerito_b2 * (t_actual - nodos_t[4]) * (t_actual - nodos_t[3])
                  + numerito_b3 * (t_actual - nodos_t[4]) * (t_actual - nodos_t[3]) * (t_actual - nodos_t[2])
                  + numerito_b4 * (t_actual - nodos_t[4]) * (t_actual - nodos_t[3]) * (t_actual - nodos_t[2]) * (t_actual - nodos_t[1]))
    t_curva.append(t_actual)
    P_curva.append(valor_en_t)
    t_actual = t_actual + 0.1

# Dibujamos todo
plt.figure(figsize=(9, 5))
plt.plot(horas_para_mostrar, lluvia_para_mostrar, "o", color="gray", label="Lluvia acumulada (Tabla 1)")
plt.plot(nodos_t, nodos_P, "o", color="tab:blue", markersize=9, label="Nodos usados {39, 42, 45, 51, 54}")
plt.plot(t_curva, P_curva, color="tab:blue", label="Polinomio de Newton grado 4")
plt.plot(48, P48_regresiva, "*", color="tab:orange", markersize=15, label=f"P(48) estimado: {P48_regresiva:.2f} mm")
plt.plot(48, P48_real, "X", color="tab:red", markersize=11, label=f"P(48) real: {P48_real:.2f} mm")

plt.xlabel("t [horas desde el 22 de junio a las 00:00]")
plt.ylabel("P(t) [mm]")
plt.title("Reconstrucción del dato perdido P(48) con Newton")
plt.legend()
plt.grid(True)

plt.savefig("results/p1_interpolacion_newton.png", dpi=150)
print("Gráfico guardado en results/p1_interpolacion_newton.png")

# Gráfico de la interpolación de Newton
# Datos reales que vamos a mostrar de las 30 a las 66
horas_para_mostrar = []
lluvia_para_mostrar = []

for i in range(len(tiempos_horas)):
    if tiempos_horas[i] >= 30 and tiempos_horas[i] <= 66:
        horas_para_mostrar.append(tiempos_horas[i])
        lluvia_para_mostrar.append(lluvia_acumulada_mm[i])

# Puntitos de la curva de Newton entre t = 39 y t = 54 es aprox entre cada 0.1 hora
t_curva = []
P_curva = []
t_actual = 39

while t_actual <= 54:
    valor_en_t = (numerito_b0
                  + numerito_b1 * (t_actual - nodos_t[4])
                  + numerito_b2 * (t_actual - nodos_t[4]) * (t_actual - nodos_t[3])
                  + numerito_b3 * (t_actual - nodos_t[4]) * (t_actual - nodos_t[3]) * (t_actual - nodos_t[2])
                  + numerito_b4 * (t_actual - nodos_t[4]) * (t_actual - nodos_t[3]) * (t_actual - nodos_t[2]) * (t_actual - nodos_t[1]))
    t_curva.append(t_actual)
    P_curva.append(valor_en_t)
    t_actual = t_actual + 0.1

# Dibujamos todo
plt.figure(figsize=(9, 5))
plt.plot(horas_para_mostrar, lluvia_para_mostrar, "o", color="gray", label="Lluvia acumulada (Tabla 1)")
plt.plot(nodos_t, nodos_P, "o", color="tab:blue", markersize=9, label="Nodos usados {39, 42, 45, 51, 54}")
plt.plot(t_curva, P_curva, color="tab:blue", label="Polinomio de Newton grado 4")
plt.plot(48, P48_regresiva, "*", color="tab:orange", markersize=15, label=f"P(48) estimado: {P48_regresiva:.2f} mm")
plt.plot(48, P48_real, "X", color="tab:red", markersize=11, label=f"P(48) real: {P48_real:.2f} mm")

plt.xlabel("t [horas desde el 22 de junio a las 00:00]")
plt.ylabel("P(t) [mm]")
plt.title("Reconstrucción del dato perdido P(48) con Newton")
plt.legend()
plt.grid(True)

plt.savefig("results/p1_interpolacion_newton.png", dpi=150)
print("Gráfico guardado en results/p1_interpolacion_newton.png")