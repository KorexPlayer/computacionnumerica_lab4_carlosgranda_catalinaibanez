# Vandermonde y Lagrange
# pregunta que hay que responder 
# ¿Cuándo y cuánto fue el peak de la crecida?

import csv
import numpy as np
import matplotlib.pyplot as plt

# primero leemos los datos del csv
tiempo_en_dias = []
caudal_m3s = []

with open("data/caudal_maule.csv") as archivo:
    lector = csv.DictReader(archivo)
    for filita in lector:
        tiempo_en_dias.append(float(filita["t_dias"]))
        caudal_m3s.append(float(filita["Q_m3s"]))

print("Datos leídos:", len(tiempo_en_dias))

# aqui elegimos los 4 nodos que pide la pregunta que es de 22 al 25 de junio
nodos_elegidos = [0, 1, 2, 3]

nodos_t = []
nodos_Q = []

for i in range(len(tiempo_en_dias)):
    if tiempo_en_dias[i] in nodos_elegidos:
        nodos_t.append(tiempo_en_dias[i])
        nodos_Q.append(caudal_m3s[i])

print("Nodos t:", nodos_t)
print("Valores Q:", nodos_Q)

# Armamos la matriz de Vandermonde A y el vector B
matriz_A = []

for t in nodos_t:
    filita = [t**3, t**2, t, 1]
    matriz_A.append(filita)

vector_B = []
for q in nodos_Q:
    vector_B.append(q)

print("Matriz A:")
for filita in matriz_A:
    print("  ", filita)
print("Vector B:", vector_B)

# 4. luego resolvemos matriz A X = B con eliminación gaussiana y pivoteo parcial
# Copiamos la matriz y el vector porque no queremos cambiar exactactamente los originales
matriz_copia = []
for filita in matriz_A:
    matriz_copia.append(filita[:])
vector_copia = vector_B[:]

cantidad_de_ecuaciones = 4

for columna in range(cantidad_de_ecuaciones):
    # buscamos la filita con el número más grande en esta columna para hacer un pivoteo
    fila_del_pivote = columna
    for fila_de_abajo in range(columna + 1, cantidad_de_ecuaciones):
        if abs(matriz_copia[fila_de_abajo][columna]) > abs(matriz_copia[fila_del_pivote][columna]):
            fila_del_pivote = fila_de_abajo

    # hacemos el intercambio de filas
    matriz_copia[columna], matriz_copia[fila_del_pivote] = matriz_copia[fila_del_pivote], matriz_copia[columna]
    vector_copia[columna], vector_copia[fila_del_pivote] = vector_copia[fila_del_pivote], vector_copia[columna]

    # tenemos que hacer ceros abajo para diagonalizar
    for fila_de_abajo in range(columna + 1, cantidad_de_ecuaciones):
        multiplicador = matriz_copia[fila_de_abajo][columna] / matriz_copia[columna][columna]
        for columna_actual in range(columna, cantidad_de_ecuaciones):
            matriz_copia[fila_de_abajo][columna_actual] = matriz_copia[fila_de_abajo][columna_actual] - multiplicador * matriz_copia[columna][columna_actual]
        vector_copia[fila_de_abajo] = vector_copia[fila_de_abajo] - multiplicador * vector_copia[columna]

# despejamos desde la última incógnita hacia arriba
solucion = [0, 0, 0, 0]

for fila_actual in range(cantidad_de_ecuaciones - 1, -1, -1):
    suma = 0
    for columna_actual in range(fila_actual + 1, cantidad_de_ecuaciones):
        suma = suma + matriz_copia[fila_actual][columna_actual] * solucion[columna_actual]
    solucion[fila_actual] = (vector_copia[fila_actual] - suma) / matriz_copia[fila_actual][fila_actual]

a3 = solucion[0]
a2 = solucion[1]
a1 = solucion[2]
a0 = solucion[3]

print("P2.1 - Coeficientes de P3(t):")
print(f"  a3 = {a3:.4f}")
print(f"  a2 = {a2:.4f}")
print(f"  a1 = {a1:.4f}")
print(f"  a0 = {a0:.4f}")

# reemplazamos los coeficientes en cada nodo y debería dar el caudal original de manera exacta
print("Verificación (P3 en cada nodo vs Q real):")
for i in range(len(nodos_t)):
    t = nodos_t[i]
    P3_en_t = a3 * t**3 + a2 * t**2 + a1 * t + a0
    print(f"  t = {t:.0f}: P3 = {P3_en_t:.4f}  |  Q real = {nodos_Q[i]:.4f}")
    

# forma de Lagrange y su respectiva 2.5
t_evaluar = 2.5

# Calculamos cada polinomio
polinomios_base = []

for k in range(len(nodos_t)):
    l_k = 1
    for i in range(len(nodos_t)):
        if i != k:
            l_k = l_k * (t_evaluar - nodos_t[i]) / (nodos_t[k] - nodos_t[i])
    polinomios_base.append(l_k)

print("P2.2 - Polinomios base de Lagrange en t = 2.5:")
for k in range(len(polinomios_base)):
    print(f"  l{k}(2.5) = {polinomios_base[k]:.4f}")

suma_de_los_l = 0
for l_k in polinomios_base:
    suma_de_los_l = suma_de_los_l + l_k
print(f"  Control: suma de los l = {suma_de_los_l:.4f} (siempre tiene que dar 1)")

# sumamos los Qk por 1k
P3_lagrange = 0
for k in range(len(nodos_Q)):
    P3_lagrange = P3_lagrange + nodos_Q[k] * polinomios_base[k]

# hacemos lo mismo pero con vandermonde
P3_vandermonde = a3 * t_evaluar**3 + a2 * t_evaluar**2 + a1 * t_evaluar + a0

print(f"  P3(2.5) con Lagrange:    {P3_lagrange:.4f} m³/s")
print(f"  P3(2.5) con Vandermonde: {P3_vandermonde:.4f} m³/s")
print(f"  Diferencia: {abs(P3_lagrange - P3_vandermonde):.10f} m³/s")

# derivamos P3, igualamos a 0 y buscamos el peak q es el maximo
coef_A = 3 * a3
coef_B = 2 * a2
coef_C = a1

print("P2.3 - Derivada de P3:")
print(f"  P3'(t) = {coef_A:.4f} t^2 + {coef_B:.4f} t + {coef_C:.4f}")

# Fórmula general de la cuadrática
discriminante = coef_B**2 - 4 * coef_A * coef_C
raiz_1 = (-coef_B + discriminante**0.5) / (2 * coef_A)
raiz_2 = (-coef_B - discriminante**0.5) / (2 * coef_A)

print(f"  Raíz 1: t = {raiz_1:.4f} días")
print(f"  Raíz 2: t = {raiz_2:.4f} días")

# Elegimos la raíz que está dentro de los datos osea entre t0 y t3
if raiz_1 >= 0 and raiz_1 <= 3:
    t_peak = raiz_1
else:
    t_peak = raiz_2

caudal_maximo = a3 * t_peak**3 + a2 * t_peak**2 + a1 * t_peak + a0

# Revisamos que sea un máximo con la segunda derivada
segunda_derivada = 6 * a3 * t_peak + 2 * a2

print(f"  Raíz con sentido físico: t* = {t_peak:.4f} días")
print(f"  P3''(t*) = {segunda_derivada:.4f} (negativo = es un máximo)")
print(f"  Caudal máximo: P3(t*) = {caudal_maximo:.4f} m³/s")

# Comprobación que la hcaemos reemplazando la t en la derivada y tiene que dar casi casi un 0
derivada_en_el_peak = coef_A * t_peak**2 + coef_B * t_peak + coef_C
print(f"  Comprobación: P3'(t*) = {derivada_en_el_peak:.2e} (tiene que dar casi 0)")

# Pasamos t* a fecha y hora
dias_completos = int(t_peak)
horas_con_decimales = (t_peak - dias_completos) * 24
horas = int(horas_con_decimales)
minutos = int((horas_con_decimales - horas) * 60)
dia_del_mes = 22 + dias_completos

print(f"  Fecha y hora del peak: {dia_del_mes} de junio a las {horas:02d}:{minutos:02d} (GMT)")

# ahora polinomio de grado 2 por los nodos {1, 2, 3}
Q1 = nodos_Q[1]
Q2 = nodos_Q[2]
Q3 = nodos_Q[3]

# restamos ecuaciones seguidas
resta_primera = Q2 - Q1
resta_segunda = Q3 - Q2

c2 = (resta_segunda - resta_primera) / 2
c1 = resta_primera - 3 * c2
c0 = Q1 - c2 - c1

print("P2.4 - Polinomio de grado 2 por t = 1, 2, 3:")
print(f"  c2 = {c2:.4f}")
print(f"  c1 = {c1:.4f}")
print(f"  c0 = {c0:.4f}")

# Verificación de 3 nodos
for t in [1, 2, 3]:
    P2_en_t = c2 * t**2 + c1 * t + c0
    print(f"  t = {t}: P2 = {P2_en_t:.4f}  |  Q real = {nodos_Q[t]:.4f}")

t_peak_grado_2 = -c1 / (2 * c2)
caudal_maximo_grado_2 = c2 * t_peak_grado_2**2 + c1 * t_peak_grado_2 + c0

dias_completos_2 = int(t_peak_grado_2)
horas_con_decimales_2 = (t_peak_grado_2 - dias_completos_2) * 24
horas_2 = int(horas_con_decimales_2)
minutos_2 = int((horas_con_decimales_2 - horas_2) * 60)
dia_del_mes_2 = 22 + dias_completos_2

print(f"  P2'(t) = {2 * c2:.4f} t + {c1:.4f}")
print(f"  Peak grado 2: t* = {t_peak_grado_2:.4f} días")
print(f"  Caudal máximo grado 2: {caudal_maximo_grado_2:.4f} m³/s")
print(f"  Fecha y hora: {dia_del_mes_2} de junio a las {horas_2:02d}:{minutos_2:02d} (GMT)")

# Comparación de los dos peaks osea sus maximos
diferencia_en_horas = (t_peak - t_peak_grado_2) * 24
diferencia_en_caudal = caudal_maximo - caudal_maximo_grado_2

print("Comparación grado 3 vs grado 2:")
print(f"  Diferencia de tiempo: {diferencia_en_horas:.4f} horas")
print(f"  Diferencia de caudal: {diferencia_en_caudal:.4f} m³/s")

# agregamos una verificación con numpy
solucion_numpy = np.linalg.solve(np.array(matriz_A), np.array(vector_B))

nombres_coeficientes = ["a3", "a2", "a1", "a0"]

print("Verificación con NumPy (np.linalg.solve):")
for i in range(len(solucion)):
    diferencia = abs(solucion[i] - solucion_numpy[i])
    print(f"  {nombres_coeficientes[i]}: nuestro = {solucion[i]:.4f} | numpy = {solucion_numpy[i]:.4f} | diferencia = {diferencia:.2e}")
    
# 9. Gráfico del peak de la crecida
# Datos reales que vamos a mostrar del 20 al 28
dias_para_mostrar = []
caudal_para_mostrar = []

for i in range(len(tiempo_en_dias)):
    if tiempo_en_dias[i] >= -2 and tiempo_en_dias[i] <= 6:
        dias_para_mostrar.append(tiempo_en_dias[i])
        caudal_para_mostrar.append(caudal_m3s[i])

# Puntitos de la curva P3 entre t = 0 y t = 3 es aprox cada 0.01 dias
paso = 0.01

t_curva_3 = []
Q_curva_3 = []
t_actual = 0
while t_actual <= 3:
    t_curva_3.append(t_actual)
    Q_curva_3.append(a3 * t_actual**3 + a2 * t_actual**2 + a1 * t_actual + a0)
    t_actual = t_actual + paso

# Puntitos de la curva P2 entre t = 1 y t = 3
t_curva_2 = []
Q_curva_2 = []
t_actual = 1
while t_actual <= 3:
    t_curva_2.append(t_actual)
    Q_curva_2.append(c2 * t_actual**2 + c1 * t_actual + c0)
    t_actual = t_actual + paso

# Dibujamos todo
plt.figure(figsize=(9, 5))
plt.plot(dias_para_mostrar, caudal_para_mostrar, "o--", color="gray", label="Caudal medio diario (Tabla 2)")
plt.plot(t_curva_3, Q_curva_3, color="tab:blue", label="P3(t) grado 3, nodos {0,1,2,3}")
plt.plot(t_curva_2, Q_curva_2, color="tab:orange", label="P2(t) grado 2, nodos {1,2,3}")
plt.plot(t_peak, caudal_maximo, "*", color="tab:blue", markersize=15, label=f"Peak grado 3: {caudal_maximo:.0f} m³/s")
plt.plot(t_peak_grado_2, caudal_maximo_grado_2, "*", color="tab:orange", markersize=15, label=f"Peak grado 2: {caudal_maximo_grado_2:.0f} m³/s")

plt.xlabel("t [días desde el 22 de junio]")
plt.ylabel("Q [m³/s]")
plt.title("Peak de la crecida del río Maule, junio 2023")
plt.legend()
plt.grid(True)

plt.savefig("results/p2_peak_crecida.png", dpi=150)
print("Gráfico guardado en results/p2_peak_crecida.png")