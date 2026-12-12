# El temporal — Lluvia en Talca y crecida del Maule
Laboratorio 4, Computación Numérica.

## Identificación

| Campo | Detalle |
|---|---|
| Integrantes | Catalina Ibañez y Carlos Granda |
| Asignatura | Computación Numérica (INF-321) — Ingeniería Civil Informática, UCM |
| Docente | Juan Manuel Cabezas Contardo |
| Sección | 2 |
| Fecha | Talca, 12 de diciembre de 2026 |
| Repositorio | https://github.com/KorexPlayer/computacionnumerica_lab4_carlosgranda_catalinaibanez |

## Planteamiento
Entre el 22 y el 26 de junio de 2023, un sistema frontal que estaba acompañado de un río atmosférico descargó lluvias intensas sobre la zona centro y zona sur de Chile. En el Maule, el río creció tanto que se tuvo que evacuar a cerca de 1.800 personas en Constitución. En este laboratorio usamos los métodos numéricos aprendidos para analizar ese evento con dos registros reales:

- **Tabla 1 — Lluvia acumulada en Talca** $P(t)$ [mm], cada 3 h, desde el 22 de junio a las 00:00 ($t = 0$) hasta el 26 de junio ($t = 96$ h). El sensor no registró el dato de $t = 48$ h. Fuente: reanálisis ERA5 (estimación de modelo, no estación DMC).
- **Tabla 2 — Caudal medio diario del río Maule** cerca de Constitución $Q(t)$ [m³/s], del 15 de junio al 15 de julio, con $t = 0$ el 22 de junio. Fuente: GloFAS, fechas en GMT.

Con estos datos respondemos cinco preguntas:

1. **Interpolación de Newton:** reconstruir el dato perdido $P(48)$ y estimar su error.
2. **Vandermonde y Lagrange:** encontrar cuándo y cuánto fue el peak de la crecida.
3. **Diferenciación numérica:** calcular la intensidad de la lluvia $P'(t)$ y la rapidez con que subió y bajó el río $Q'(t)$.
4. **Integración de Newton-Cotes:** calcular el volumen de agua que evacuó el Maule en 12 días y compararlo con el embalse Colbún.
5. **Volúmenes llovidos:** calcular el agua que cayó sobre Talca y relacionar derivación e integración.

Todos los métodos están implementados por nosotros en Python (`src/`), trabajamos con 4 decimales y NumPy se usó solo para verificar.

---

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

### 1.1 Tabla de diferencias divididas
Nodos: $S = \{39, 42, 45, 51, 54\}$. No son equiespaciados porque falta t = 48 (de 45 a 51 hay 6 h).

Fórmulas usadas:
$$f[x_k, x_{k+1}] = \frac{P(x_{k+1}) - P(x_k)}{x_{k+1} - x_k} \qquad f[x_k, \dots, x_{k+i}] = \frac{f[x_{k+1}, \dots, x_{k+i}] - f[x_k, \dots, x_{k+i-1}]}{x_{k+i} - x_k}$$

| k | $t_k$ [h] | $P(t_k)$ [mm] | Orden 1 | Orden 2 | Orden 3 | Orden 4 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 39 | 74.4000 | 0.9000 | -0.0778 | 0.0213 | -0.0024 |
| 1 | 42 | 77.1000 | 0.4333 | 0.1778 | -0.0145 | |
| 2 | 45 | 78.4000 | 2.0333 | 0.0037 | | |
| 3 | 51 | 90.6000 | 2.0667 | | | |
| 4 | 54 | 96.8000 | | | | |

Cada fila k parte en el nodo $t_k$. Por ejemplo, la fila 1 tiene $f[42,45]$, $f[42,45,51]$ y $f[42,45,51,54]$.

Ejemplos de reemplazo:
- Orden 1: $f[45, 51] = \frac{90.6 - 78.4}{51 - 45} = \frac{12.2}{6} = 2.0333$ mm/h
- Orden 2: $f[39, 42, 45] = \frac{0.4333 - 0.9000}{45 - 39} = -0.0778$
- Orden 3: $f[39, \dots, 51] = \frac{0.1778 - (-0.0778)}{51 - 39} = 0.0213$
- Orden 4: $f[39, \dots, 54] = \frac{-0.0145 - 0.0213}{54 - 39} = -0.0024$

Las de orden 1 son la intensidad media de la lluvia en cada tramo: entre las 45 h y las 54 h llovió más de 2 mm/h, el doble que antes.

### 1.2 Fórmula de Newton y estimación de P(48)
$t = 48$ está a 9 h de $x_0 = 39$ y a 6 h de $x_4 = 54$, así que está más cerca de $x_4$. Por eso usamos la **fórmula regresiva**, con la diagonal de abajo de la tabla:

$$N(t) = P[x_4] + f[x_3,x_4](t-x_4) + f[x_2,x_3,x_4](t-x_4)(t-x_3) + f[x_1,\dots,x_4](t-x_4)(t-x_3)(t-x_2) + f[x_0,\dots,x_4](t-x_4)(t-x_3)(t-x_2)(t-x_1)$$

Reemplazando:
$$N(48) = 96.8 + 2.0667(-6) + 0.0037(-6)(-3) + (-0.0145)(-6)(-3)(3) + (-0.0024)(-6)(-3)(3)(6)$$
$$N(48) = 96.8000 - 12.4000 + 0.0667 - 0.7833 - 0.7733 = \mathbf{82.9100 \text{ mm}}$$

(Los términos se calcularon con los coeficientes sin redondear.)

**¿Cambia con la fórmula progresiva?** No. Con la diagonal de arriba:
$$N(48) = 74.4000 + 8.1000 - 4.2000 + 3.4500 + 1.1600 = 82.9100 \text{ mm}$$

Da lo mismo porque por 5 puntos distintos pasa un **único** polinomio de grado ≤ 4: progresiva y regresiva son dos formas de escribirlo. La diferencia es que en la regresiva los términos corrigen menos (parte en 96.8 y ajusta), mientras que en la progresiva se mueven más. Por eso, si se cortara la fórmula antes, la regresiva aproximaría mejor.

**Interpretación:** a las 00:00 del 24 de junio se habrían acumulado aproximadamente 82.91 mm de lluvia.

### 1.3 Error estimado con el nodo t = 57
Agregamos $(57, 102.2)$. En Newton solo se agrega una diagonal nueva:

| Orden | Nuevo valor |
| --- | --- |
| 1 | $f[54, 57] = 1.8000$ |
| 2 | $f[51, 54, 57] = -0.0444$ |
| 3 | $f[45, \dots, 57] = -0.0040$ |
| 4 | $f[42, \dots, 57] = 0.0007$ |
| 5 | $f[39, \dots, 57] = 0.000171$ |

$$E(48) \approx f[x_0,\dots,x_5](48-39)(48-42)(48-45)(48-51)(48-54) = 0.000171 \cdot (9)(6)(3)(-3)(-6) = 0.000171 \cdot 2916 = \mathbf{0.5000 \text{ mm}}$$

**Interpretación:** según esta estimación, el valor real estaría unos 0.5 mm **por encima** de 82.91 mm, o sea, cerca de 83.41 mm.


### 1.4 Error real y análisis
Valor real recuperado: $P(48) = 82.4$ mm.

| | Valor |
| --- | --- |
| Error real (real − estimado) | $82.4 - 82.91 = -0.5100$ mm |
| Error absoluto | $\lvert -0.5100 \rvert = 0.5100$ mm |
| Error relativo | $\frac{0.5100}{82.4} = 0.0062$ (0.62 %) |
| Error estimado (P1.3) | $+0.5000$ mm |

**Magnitud:** casi igual (0.50 vs 0.51 mm). La fórmula del error acertó el tamaño, y un 0.62 % es un error chico.

**Signo:** opuesto. La estimación decía que el real estaba por encima, pero está por debajo: el polinomio **sobreestimó** la lluvia.

**¿Qué hipótesis no se satisface?** La suposición de la fórmula del error es que P(t) es suave y tiene cinco derivadas continuas, y que la quinta derivada se comporta de manera similar en todo el intervalo. La lluvia no es de esta manera: llueve a intervalos (con pausas, chaparrones, cambios repentinos de intensidad), por lo que el nodo t = 57 no refleja lo que sucedió cerca de t = 48. Asimismo, los datos provienen de un modelo (ERA5) y se han redondeado a 0.1 mm.

![Interpolación de Newton](results/p1_interpolacion_newton.png)

---

## Pregunta 2 — Peak de la crecida (Vandermonde y Lagrange)

### 2.1 Sistema de Vandermonde
Nodos: $S = \{0, 1, 2, 3\}$ (22 al 25 de junio). Buscamos $P_3(t) = a_3 t^3 + a_2 t^2 + a_1 t + a_0$ que pase por los 4 puntos. Cada fila de la matriz es $[t^3, t^2, t, 1]$:

$$\begin{bmatrix} 0 & 0 & 0 & 1 \\ 1 & 1 & 1 & 1 \\ 8 & 4 & 2 & 1 \\ 27 & 9 & 3 & 1 \end{bmatrix} \begin{bmatrix} a_3 \\ a_2 \\ a_1 \\ a_0 \end{bmatrix} = \begin{bmatrix} 1072.99 \\ 3442.50 \\ 5481.77 \\ 5210.95 \end{bmatrix}$$

Lo resolvimos con eliminación gaussiana con pivoteo parcial. El pivoteo fue necesario porque la primera fila parte con 0, entonces no se podía usar como pivote. Resultado:

| Coeficiente | Valor |
| --- | --- |
| $a_3$ | -329.9750 |
| $a_2$ | 824.8050 |
| $a_1$ | 1874.6800 |
| $a_0$ | 1072.9900 |

$$P_3(t) = -329.9750\,t^3 + 824.8050\,t^2 + 1874.6800\,t + 1072.9900 \quad [\text{m}^3/\text{s}]$$

Verificamos reemplazando en los 4 nodos y se recupera exactamente cada caudal. El $a_3$ negativo tiene sentido: el río sube y después baja, y un cúbico con $a_3 < 0$ termina cayendo.


### 2.2 Forma de Lagrange y verificación en t = 2,5
Polinomios base para $\{0, 1, 2, 3\}$:

$$l_0(t) = \frac{(t-1)(t-2)(t-3)}{-6} \quad l_1(t) = \frac{t(t-2)(t-3)}{2} \quad l_2(t) = \frac{t(t-1)(t-3)}{-2} \quad l_3(t) = \frac{t(t-1)(t-2)}{6}$$

$$P_3(t) = 1072.99\,l_0(t) + 3442.50\,l_1(t) + 5481.77\,l_2(t) + 5210.95\,l_3(t)$$

En $t = 2.5$:

| | $l_0$ | $l_1$ | $l_2$ | $l_3$ |
| --- | --- | --- | --- | --- |
| Valor en 2.5 | 0.0625 | -0.3125 | 0.9375 | 0.3125 |

Control: $0.0625 - 0.3125 + 0.9375 + 0.3125 = 1$ ✓

$$P_3(2.5) = 1072.99(0.0625) + 3442.50(-0.3125) + 5481.77(0.9375) + 5210.95(0.3125) = 5758.8619 \text{ m}^3/\text{s}$$

Con Vandermonde: $-329.975(2.5)^3 + 824.805(2.5)^2 + 1874.68(2.5) + 1072.99 = 5758.8619$ m³/s.

Las dos formas dan lo mismo porque el polinomio interpolante es **único**: Vandermonde y Lagrange son dos caminos para llegar al mismo $P_3$.


### 2.3 Peak con P₃(t)
Derivamos e igualamos a cero:

$$P_3'(t) = 3a_3 t^2 + 2a_2 t + a_1 = -989.9250\,t^2 + 1649.6100\,t + 1874.6800 = 0$$

Con la fórmula general:

$$t = \frac{-1649.61 \pm \sqrt{1649.61^2 - 4(-989.925)(1874.68)}}{2(-989.925)} \;\Rightarrow\; t_1 = -0.7755, \quad t_2 = 2.4419 \text{ días}$$

- $t_1 = -0.7755$ queda **antes** del 22 de junio, fuera de los datos, y ahí $P_3'' > 0$, así que sería un mínimo. No tiene sentido físico.
- $t_2 = 2.4419$ está dentro de $[0, 3]$ y $P_3''(2.4419) = -3185.0249 < 0$, entonces es un **máximo** ✓

$$t^* = 2.4419 \text{ días} \qquad P_3(t^*) = \mathbf{5764.2986 \text{ m}^3/\text{s}}$$

**Fecha y hora:** $2.4419$ días son 2 días y $0.4419 \cdot 24 = 10.61$ h, o sea, el **24 de junio a las 10:36 GMT**. En hora de Chile (UTC−4 en junio de 2023) serían cerca de las **06:36**.

**Interpretación:** el Maule habría alcanzado su máximo la mañana del 24 de junio, con unos 5764 m³/s, más de 20 veces el caudal que traía antes del temporal (268.15 m³/s).


### 2.4 Peak con el polinomio de grado 2 y comparación
Con $\{1, 2, 3\}$ planteamos $P_2(t) = c_2 t^2 + c_1 t + c_0$. Restando ecuaciones seguidas:

$$2c_2 = (5210.95 - 5481.77) - (5481.77 - 3442.50) \;\Rightarrow\; c_2 = -1155.0450$$
$$c_1 = (5481.77 - 3442.50) - 3c_2 = 5504.4050 \qquad c_0 = 3442.50 - c_2 - c_1 = -906.8600$$

$$P_2'(t) = -2310.0900\,t + 5504.4050 = 0 \;\Rightarrow\; t^* = 2.3828 \text{ días} \qquad P_2(t^*) = \mathbf{5650.9958 \text{ m}^3/\text{s}}$$

Fecha y hora: **24 de junio a las 09:11 GMT** (cerca de las 05:11 en Chile).

| | Grado 3 ($\{0,1,2,3\}$) | Grado 2 ($\{1,2,3\}$) |
| --- | --- | --- |
| $t^*$ [días] | 2.4419 | 2.3828 |
| Fecha y hora (GMT) | 24 jun, 10:36 | 24 jun, 09:11 |
| Caudal máximo [m³/s] | 5764.2986 | 5650.9958 |
| ¿Interpolación o extrapolación? | Interpolación ($2.44 \in [0,3]$) | Interpolación ($2.38 \in [1,3]$) |

Ambos coinciden en que la mañana del 24 de junio fue el pico. Tienen una diferencia aproximada de ~1.4 h y ~113 m³/s (2 %). El de grado 3 abarca el 22 de junio, cuando el río tuvo un aumento de nivel muy rápido, lo cual hace que el pico sea más alto y se produzca un poco más tarde. No obstante, debe tenerse en cuenta que la tabla muestra **promedios diarios**, por lo que el pico instantáneo real podría ser más alto que los dos.

![Peak de la crecida](results/p2_peak_crecida.png)

---

## Pregunta 3 — Tasas de variación (Diferenciación numérica)

### 3.1 Tabla de P′(t) con h = 3 h
Usando la formula centrada interior = $f'(x) \approx \frac{f(x+h) - f(x-h)}{2h}$
| t[h] | 6 | 18 | 30 | 54 | 78 |
| --- | --- | --- | --- | --- | --- |
|  P'(t) [mm/h]  | 3.7000 | 2.7167 | 2.4833 | 1.9333 | 4.5000 |

![Tabla de P'(t)](results/p3_intensidad_lluvia.png)

El momento en que la lluvia fue mas intensa fue en la hora 78, es decir, t = 78 h, con 4.5000 $\frac{mm}{h}$.
### 3.2 P′(78) con h = 1 h
Usando la misma formula anterior pero con h = 1, nos entrega que P'(78) = $\frac{148.7 - 141.5}{2(1)}$ = 3.6000 $\frac{mm}{h}$, lo cual podemos comparar con h = 3, el cual es de 4.5000 $\frac{mm}{h}$.

Sabemos que el paso de 1 hora representa mejor la intensidad en t = 78 h, por dos razones. Primero, el error de truncamiento de la fórmula centrada es $O(h^2)$: al pasar de h = 3 h a h = 1 h, el error teórico se reduce unas 9 veces ($3^2/1^2 = 9$). Segundo, con h = 3 h la fórmula promedia entre las 75 h y las 81 h, e incluye el chubasco de 75 a 78 h (casi 25.5 mm en 3 horas), lo que infla el resultado; con h = 1 h solo mira entre las 77 h y las 79 h, así que se acerca más a la intensidad en ese instante.


### 3.3 Mayor intensidad en m³/h sobre Talca
Para hacer la conversion tenemos que la comuna de Talca mide alrededor
232 $km^2$, a su vez para poder convertir a $\frac{m^3}{h}$ podemos usar 0.001 para pasar de mm a m y asi realizar la siguiente multiplicacion: $$4.500\frac{mm}{h} \cdot 0.001 \cdot 232 \cdot 10^6 m^2 = 1044000.0000 \frac{m^3}{h}$$

### 3.4 Tabla de Q′(t) del río Maule
| t[días] | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Q'(t)[($m^3$/s)/día] | 2204.3900 | 884.2250 | -975.4700 | -1398.2450 | -775.1500 | -377.9350 | -261.3600 |

![Tabla de Q'(t)](results/p3_tasa_caudal.png)

El primer día, t=1, fue el día de mayor incremento, con 2204.3900 (m^3/s)/día, y el cuarto día, t=4, fue el de mayor descenso, con -1398.2450 (m^3/s)/día.
El cambio de signo de $Q'$ ocurre entre el día 2 y el día 3.
Esto se relaciona directamente con el peak de la pregunta 2: que $Q'$ pase de positivo en $t = 2$ (884.2250) a negativo en $t = 3$ (-975.4700) significa que el río dejó de subir y empezó a bajar entre el 24 y el 25 de junio. Eso confirma el peak encontrado en la P2, en $t^* = 2.4419$ días con $P_3$ y $t^* = 2.3828$ días con $P_2$, ambos dentro de ese tramo (24 de junio en la mañana). Además, que $Q'(2)$ sea mucho menor que $Q'(1)$ muestra que el río ya venía frenando su subida justo antes del máximo, como se ve en el gráfico de la P2.

---

## Pregunta 4 — Volumen evacuado por el Maule (Newton-Cotes por tramos)
El volumen de agua que paso por el rio desde el 22 de junio hasta el 4 de julio es la integral del caudal en esos 12 dias (13 nodos, 0 - 12)
V = $\int Q(t) dt$ con h = 1 dia = 86400 s
### 4.1 Trapecio
Usando la Regla del trapecio tenemos la siguiente formula, $\frac{h}{2} \cdot [f(x_0) + f(x_1)]$.
Con h = 86400 s, haremos un paso de ejemplo:
$$\frac{86400}{2} \cdot [1072.99 + 3442.50] = 195,069,168m^3$$

Entonces sumaremos este resultado con el siguiente y asi tomando para la Regla del Trapecio 12 tramos, luego tendremos que el resultado final fue de 2652.2549 $Mm^3$.
### 4.2 Simpson 1/3
Usando la Regla de Simpson $\frac{1}{3}$ tenemos la siguiente formula, $\frac{h}{3} \cdot [f(x_0) + 4\cdot f(x_1) + f(x_2)]$.
Con h = 86400 s, haremos un paso de ejemplo:
$$\frac{86400}{3} \cdot [1072.99 + 4\cdot 3442.50 + 5481.77] = 585,353,088 m^3$$

Luego seguiremos sumandole el siguiente al resultado actual y asi usando 6 bloques de 2 tramos hasta que quedamos con el siguiente resultado el cual fue de 2666.1292 $Mm^3$.
### 4.3 Simpson 3/8
Usando la Regla de Simpson $\frac{3}{8}$ tenemos la siguiente formula, $\frac{3h}{8} \cdot [f(x_0) + 3\cdot f(x_1) + 3\cdot f(x_2) + f(x_3)]$.
Con h = 86400 s, haremos un paso de ejemplo:
$$\frac{3 \cdot 86400}{8} \cdot [1072.99 + 3\cdot 3442.50 + 3\cdot 5481.77 + 5210.95] = 1,071,038,700m^3$$
Seguiremos como en los metodos anteriores sumando cada resultado al anterior, en este caso usaremos 4 bloques de 3 tramos a lo que al final el resultado fue de 2666.2148 $Mm^3$.
### 4.4 Newton-Cotes n = 4
Usando la Regla de Newton-Cotes con n = 4 tenemos la siguiente formula, $\frac{2h}{45} \cdot [7\cdot f(x_0) + 32\cdot f(x_1) + 12\cdot f(x_2) + 32\cdot f(x_3) + 7\cdot f(x_4)]$.
Con h = 86400 s, haremos un paso de ejemplo:
$$\frac{2 \cdot 86400}{45} \cdot [7\cdot 1072.99 + 32\cdot 3442.50 + 12\cdot 5481.77 + 32\cdot 5210.95 + 7\cdot 3530.83] = 1,439,686,579 m^3$$
Con esto entonces iremos realizando la suma de cada resultado teniendo de esta manera 3 bloques de 4 tramos, a lo que el resultado final fue de 2659.9633 $Mm^3$.

#### Grafico de todos los metodos

![Grafico de todos los metodos](results/p4_volumen_acumulado.png)

### 4.5 Exceso comparado con Colbún
Para responder esta pregunta tenemos los siguientes datos, volumen caudal del rio sin temporal = 268.15 $m^3$/s, t = 12 dias, dia = 86400 s, capacidad de embalse colbun = 1544 $Mm^3$, con estos datos realizaremos los siguientes calculos, el volumen base = $\frac{268.15 \cdot (12 \cdot 86400)} {10^6}$, luego el exceso que es la resta del volumen con (simpson $\frac{1}{3}$ - volumen base).
Por ultimo para hacer la comparacion dividiremos $\frac{exceso}{capacidad \space colbun} \cdot 100$, todo esto nos deja los siguientes resultados:
| Métrica | Valor |
|---|---|
|Volumen base (sin temporal)| 278.0179 $Mm^3$ |
|Exceso (Simpson 1/3)| 2388.1113 $Mm^3$ |
|Porcentaje de Colbún| 154.6704 % |

![Volumen Acumulado](results/p4_comparacion_colbun.png)

Con esto podemos ver que el exceso de agua por el temporal es más de 1.5 veces la capacidad total del embalse Colbún.

---

## Pregunta 5 — Volúmenes llovidos sobre Talca y análisis crítico
### 5.1 Volumen total y piscinas olímpicas
Como hemos sabido anteriormente en la Pregunta 3 usaremos la superficie de Talca con 232 $Km^2$ a su vez usaremos P(96) el cual la podemos plasmar en una multiplicacion de la siguiente manera:
$$155.8000 \cdot 0.001 \cdot 232 \cdot 10^6$$
Este nos entrega que el volumen total en $m^3$ es de 36145600.0000 $m^3$, si quisieramos compararlo con piscinas olimpicas esto nos daria un total de 14458.2400 piscinas (con piscinas olimpicas de 2500 $m^3$).

![Volumen total y piscinas olimpicas](results/p5_lluvia_acumulada.png)

### 5.2 Lluvia del 23 y 24 de junio
Ya habíamos calculado antes P(48) en la pregunta 1, y ahora lo utilizaremos junto con un dato real que se nos proporcionó (P(48) = 82.4 mm) para calcular un valor relacionado con la precipitación de los días 23 y 24 de junio. Para ello, emplearemos el valor estimado de P(48). Para determinar la cantidad de lluvia de cada uno de esos días, tomamos la diferencia entre las 00:00 del día 23 y las 00:00 del día 24, lo cual nos da la lluvia estimada del 23. Luego, desde las 00:00 del 24 hasta las 00:00 del 25, obtenemos la lluvia estimada del 24, haremos esto con el estimado y con el real, y luego restamos la cantidad del dia real con el estimado tal que queda de la siguiente manera:
- P(24) = 54.6000 mm y P(72) = 114.8000 mm
- Con P(48) estimado (82.9100 mm):
    - 23 de junio: 82.9100 mm - 54.6000 mm = 28.3100 mm
    - 24 de junio: 114.8000 mm - 82.9100 mm = 31.8900 mm
- Con P(48) real (82.4000 mm):
    - 23 de junio: 82.4000 mm - 54.6000 mm = 27.8000 mm
    - 24 de junio: 114.8000 mm - 82.4000 mm = 32.4000 mm
- Cambio (real - estimado):
    - 23 de junio: 27.8000 mm - 28.3100 mm = -0.5100 mm
    - 24 de junio: 32.4000 mm - 31.8900 mm = 0.5100 mm

![23 junio y 24 junio P(48) real vs estimado](results/p5_lluvia_diaria.png)

Como podemos ver, el total de los dos días no cambia (60.2000 mm en ambos casos), solo se reparte distinto: con el valor real, 0.5100 mm que el estimado le asignaba al 23 de junio en realidad cayeron el 24. Esto pasa porque P(48) es justo el límite entre los dos días, así que lo que sobra en uno falta en el otro.

### 5.3 Relación con el Teorema Fundamental del Cálculo
Pensando en la siguiente Formula tenemos que:
  $$\int_0^{96} i(t)\,dt = \int_0^{96} P'(t)\,dt = P(96) - P(0)$$


  Como la intensidad de lluvia es la derivada de la lluvia acumulada ($i(t) = P'(t)$), el Teorema Fundamental del Cálculo garantiza que integrar la tasa $i(t)$ entre $0$ y $96\text{ h}$ devuelve la variación neta acumulada $P(96) - P(0)$. Esto une ambas preguntas como operaciones inversas: en la **Pregunta 3** se derivó numéricamente la lluvia acumulada $P(t)$ para obtener su tasa instantánea $i(t)$, mientras que en la **Pregunta 4** se integró numéricamente una tasa de flujo $Q(t)$ para recuperar el volumen total acumulado.

### 5.4 ¿Qué volumen es más confiable?
Mi opinión es que los volúmenes más confiables son los de Simpson, porque Simpson 1/3 y Simpson 3/8 son dos métodos distintos y dan casi el mismo resultado (2666.1292 vs 2666.2148 Mm³, una diferencia menor al 0.01 %), lo que indica que el cálculo ya es estable. El Trapecio ($O(h^2)$) une los puntos con rectas y corta la curva en la zona del peak, por eso da menos (2652.2549 Mm³). Newton-Cotes n = 4 ($O(h^6)$) usa un polinomio de grado 4 por bloque, que necesita una curva muy suave y puede oscilar con un peak tan brusco como el del 24 de junio. De todas formas, los cuatro se basan en promedios diarios, así que el error de los datos es mayor que la diferencia entre métodos.

---

## Conclusiones
**Sobre los resultados:**

- **P1:** con Newton de grado 4, reconstruimos $P(48) \approx 82.91$ mm; el valor real era 82.4 mm, lo que representa un error relativo del 0.62 %. La fórmula del error fue correcta en cuanto a la magnitud (0.50 mm frente a 0.51 mm), pero no en el signo, ya que la lluvia no es una función suave: se produce de manera intermitente, con chubascos y pausas.
- **P2:** El hecho de que Vandermonde y Lagrange proporcionaran el mismo polinomio confirma la unicidad del interpolante. El pico del Maule fue aproximadamente a las **10:36 GMT del 24 de junio** con **5764 m³/s** (grado 3), y a las **09:11 GMT** con **5651 m³/s** (grado 2). Los dos son interpolación.
- **P3:** La precipitación fue más fuerte a las 78 horas (4.5 mm/h con h = 3 h, aproximadamente 1.04 millones de m³/h en Talca). Con un valor de h igual a 1, la intensidad en ese momento fue de 3.6 mm/h; un h más pequeño representa de mejor manera la intensidad en ese momento. $Q'$ tiene un cambio de signo entre $t=2$ y $t=3$, que es el mismo periodo en el que se produce el máximo de la P2.
- **P4:** Las cuatro reglas establecieron entre 2652 y 2666 Mm³. Las dos Simpson son casi iguales (≈ 2666 Mm³). El sobrante por el temporal (≈ 2388 Mm³) es mayor que **1.5 veces la capacidad del embalse Colbún**.
- **P5:** Cayeron sobre Talca aproximadamente 36.1 millones de m³, lo que equivale a unas 14 458 piscinas olímpicas. El error de $P(48)$ solo traspasa 0.51 mm de un día al siguiente, sin cambiar el total.

**Sobre los métodos:**

- Si se imponen las mismas condiciones, los procedimientos de interpolación producen el mismo polinomio. Seleccionar uno u otro depende de la **comodidad de cálculo**, no de la exactitud: Para la adición de nodos, se usa Newton (P1.3), mientras que para obtener el polinomio explícito y derivarlo (P2), se utiliza Vandermonde/Lagrange.
- El Teorema Fundamental del Cálculo conecta todo: si derivamos la lluvia acumulada, obtenemos la intensidad (P3); si integramos una tasa, conseguimos un total acumulado (P4 y P5).
- La principal restricción no fue el orden del error de las fórmulas, sino los **datos**: el modelo de la lluvia tiene una resolución de 0,1 mm, y el caudal se basa en **promedios diarios** en lugar de en mediciones instantáneas. Por ello, los resultados son estimaciones adecuadas del evento, aunque no son cifras precisas.

## Reproducibilidad

| Cosa | Versión |
|---|---|
| Python | 3.12.4 |
| numpy | 2.3.1 |
| matplotlib | 3.9.0 |
| Comando | `pip install -r requirements.txt` y luego cada script de `src/` |

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---|---|---|---|---|---|
| 1 | Estructura | Claude Opus 5.5 | "Estructura de carpetas parecida a nuestro trabajo anterior" | Estructura de carpetas, CSV de datos y comandos de git | Comparé los CSV con las Tablas 1 y 2 del enunciado |
| 2 | Estructura | Claude Opus 5.5 | "Formato inspirado en nuestro trabajo anterior en el que tuvimos un 7" | Formato del README e informe basado en el parcial anterior | Revisé que se cumplieran los 5 elementos del README y el orden del informe que pide el enunciado |
| 3 | Estructura | Gemini Hydrogen 4 | crea una plantilla de .gitignore de python, mantenlo sencillo. | El fragmento de codigo proporcionado | Al subir los codigos al github no se subio ninguno de los archivos marcados |
| 4 | P3 | Gemini Hydrogen 4 | Escribe una función en Python puro usando csv.DictReader llamada cargar_lluvia(ruta_csv) que lea un CSV con columnas t_h y P_mm, convierta t_h a entero y P_mm a flotante ignorando filas donde P_mm esté vacío, y retorne un diccionario {t_h: P_mm}. | La funcion entregada | Verifique que los datos fuesen los mismos que los que existian dentro del documento csv.|
| 5 | P3 | Gemini Hydrogen 4 | Escribe una función en Python puro usando csv.DictReader llamada cargar_caudal(ruta_csv) que lea un CSV con columnas t_dias y Q_m3s, convierta t_dias a entero y Q_m3s a flotante, y retorne un diccionario {t_dias: Q_m3s}. | La funcion entregada | Verifique que los datos fuesen los mismos que los que existian dentro del documento csv.|
| 6 | P3.1 y P3.4 | Gemini Hydrogen 4 | En Python puro usando csv y os, escribe una función guardar_tabla_csv(ruta_csv, encabezados, datos_dict) que cree la carpeta destino con os.makedirs(..., exist_ok=True) y guarde un CSV UTF-8 con encabezados y cada par (clave, valor) de datos_dict formateado a 4 decimales. Luego, al final de main() en p3_derivacion.py, úsala para exportar el diccionario intensidades a ../results/p3_intensidad_lluvia.csv (columnas t_h, P_prima_mm_h) y el diccionario tasas_q a ../results/p3_tasa_caudal.csv (columnas t_dias, Q_prima_m3s_dia). | El codigo entregado|Para verificarlo revise que los datos de las tablas fueran concordantes entre los datos y el csv|
| 7 | P5.3 | Gemini Hydrogen 4 | Explica por qué $P(96) - P(0)$ corresponde a la integral definida de la intensidad de lluvia $i(t)$ entre $0$ y $96$ horas usando el Teorema Fundamental del Cálculo, y relaciona este resultado con la derivación numérica de la lluvia acumulada (Pregunta 3) y la integración numérica del caudal para obtener volumen acumulado (Pregunta 4). | La respuesta entregada | Para verificar esto me fui al libro Cálculo de una variable Trascendentes Tempranas Séptima Edicion James Stewart, en donde en la pagina 393 en el apartado de "La derivacion y la integracion como procesos inversos" Hablan del mismo tema, siendo que si se deriva P'(t) y luego se integra i(t) entonces la respuesta seria la diferencia de los limites pero en P'(t), luego revisando los calculos tiene sentido que uno sea integracion y la otra derivacion.|
| 8 | P1.1 a P1.4 | Claude Opus 5.5 | "para newton quiero usar el valor del numerito b0, b1, etc para buscar el valor de cada orden pero en codigo no se como poner la parte de las diferencias, como sería en código" | Código de las diferencias divididas por orden, elección de los coeficientes b0–b4 de la diagonal y evaluación de Newton en t = 48 | Calculé a mano f[39,42] = 0.9000, f[42,45] = 0.4333 y f[45,51] = 2.0333, y coincidieron con el código. La progresiva y la regresiva dieron el mismo P(48) = 82.9100 mm |
| 9 | P1 y P2 | Claude Opus 5.5 | "para hacer la verificación con numpy exactamente como se hace y que valores tengo que tomar?" | Uso de np.polyfit/np.polyval en P1 y np.linalg.solve en P2, usando nuestros mismos nodos y matriz | En P1 NumPy dio P(48) = 82.9100 mm, igual que Newton (diferencia ≈ 10⁻¹¹). En P2 los coeficientes coincidieron con nuestro Gauss (diferencia ≈ 10⁻¹²) |
| 10 | P2.3 y P2.4 | Claude Opus 5.5 | "puedes revisarme si la formula cuadratica está bien y también, para revisar los maximos puedo tomar las raices que ya tenia dentro de los datos y otro cosa como algo asi de seundo maximo" | Revisión de la fórmula cuadrática aplicada a P₃'(t), criterio de elegir la raíz dentro de [0, 3] y uso de la segunda derivada para confirmar el máximo | Evalué P₃' en la raíz y obtuve ≈ 0. P₃''(2.4419) = -3185.02 < 0 confirma máximo, y en la otra raíz P₃'' > 0 (mínimo) |
| 11 | P1 y P2 (results) | Claude Opus 5.5 | "quiero mostrar los graficos pero que se guarden en ese apartado chiquito que tenemos de results, como hago que viaje para alla" | Uso de plt.savefig con la ruta results/ para guardar los gráficos de P1 y P2, y la opción de rutas con os | Corrí los scripts desde la raíz y revisé que p1_interpolacion_newton.png y p2_peak_crecida.png aparecieran en results/ y se vieran en el informe |
| 12 | P3 (results) | Gemini Hydrogen 4 | Escribe un script en Python con csv, os y matplotlib.pyplot que lea ../results/p3_intensidad_lluvia.csv (t_h, P_prima_mm_h) y ../results/p3_tasa_caudal.csv (t_dias, Q_prima_m3s_dia). Genera y guarda en ../results/ dos gráficos: (1) p3_intensidad_lluvia.png con barras de P'(t) para h = 3 h, destacando el máximo en t = 78 h y agregando el punto comparativo P'(78) = 3.6000 mm/h con h = 1 h; (2) p3_tasa_caudal.png con barras de Q'(t) coloreando valores positivos y negativos, una línea horizontal en 0 y una línea vertical punteada en t = 2.5 señalando el cambio de signo. | El script para crear los graficos | Despues de ejecutados revise que los datos fueran correctos con respecto a lo entregado por terminal.|
| 13 | P5 (results) | Gemini Hydrogen 4 | Escribe un script en Python con csv, os y matplotlib.pyplot que lea ../data/lluvia_talca.csv (ignorando filas vacías) y guarde en ../results/ dos imágenes independientes (con figuras separadas fig1, ax1 y fig2, ax2 de tamaño 7.5 x 4.6): (1) p5_lluvia_acumulada.png con la curva de lluvia acumulada P(t) destacando P(48) estimado (82.9100 mm) frente a P(48) real (82.4000 mm); y (2) p5_lluvia_diaria.png con un gráfico de barras agrupadas comparando la lluvia diaria del 23 y 24 de junio calculada con ambos valores de P(48), etiquetando cada barra con 4 decimales. | El script para crear los graficos | Despues de ejecutados revise que los datos fueran correctos con respecto a lo entregado por terminal.|
| 14 | P4 (results) | Gemini Hydrogen 4 | Escribe un script en Python con os y matplotlib.pyplot que importe cargar_caudal, trapecio_tramos, simpson_1_3_bloques, simpson_3_8_bloques y newton_cotes desde p4_integracion. Cada función retorna (total, proceso) en m^3. Crea una función acumulado_mm3(valores_m3) en Python puro que convierta cada elemento a Mm^3 dividiendo por 1e6 y devuelva la suma acumulada. Luego, grafica en ../results/p4_volumen_acumulado.png las curvas acumuladas por bloque para las 4 reglas usando las listas proceso, y en ../results/p4_comparacion_colbun.png una figura de 2 paneles comparando los 4 totales en Mm^3 y el exceso de Simpson 1/3 sobre el caudal base (278.0179 Mm^3) frente a la capacidad del embalse Colbún (1544 Mm^3). | El script para crear los graficos | Despues de ejecutados revise que los datos fueran correctos con respecto a lo entregado por terminal.|
| 15 | P3, P4 y P5 | Gemini Hydrogen 4 | "Entregame la manera de verificar los resultados de P3, P4 y P5 usando numpy." | Los Scripts para cada uno, metidos en funciones en cada script | Verificamos que los resultados sean parecidos o iguales que con los calculos realizados |

**Error de la IA detectado:** el README que propuso la IA tenía mal el nombre del archivo `lluvia_talca_horaria_Extra.csv` (lo escribió con minúscula). Lo detectamos porque el código de P3 lo usa con E mayúscula, y lo corregimos.
A su vez en la creacion de las graficas para los scripts p3, p4 y p5, colocaba comas que sobran en las llamadas a las funciones, estas fueron removidas para evitar cualquier error.

## Fuentes
- Enunciado del Laboratorio 4 «Sistema frontal de junio 2023 en el Maule», Computación Numérica (INF-321), UCM, diciembre de 2026.
- Material de clases: Interpolación polinomial (Lagrange, Newton y Hermite).
- Datos: ERA5 y GloFAS vía Open-Meteo; superficie de Talca (BCN); capacidad de Colbún (DGA).
- Fuentes Bibliograficas: Stewart, J. (2011). Single variable calculus: Early Transcendentals. Cengage Learning.