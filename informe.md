# El temporal — Lluvia en Talca y crecida del Maule
Laboratorio 4, Computación Numérica.

## Identificación

| Campo | Detalle |
|---|---|
| Integrantes | Catalina Ibañez y Carlos Granda |
| Asignatura | Computación Numérica (INF-321) — Ingeniería Civil Informática, UCM |
| Docente | Juan Manuel Cabezas Contardo |
| Sección | 2 |
| Fecha | Talca, _(completar)_ de diciembre de 2026 |
| Repositorio | https://github.com/KorexPlayer/computacionnumerica_lab4_carlosgranda_catalinaibanez |

## Planteamiento
_(pendiente)_

---

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

### 1.1 Tabla de diferencias divididas
_(pendiente)_

### 1.2 Fórmula de Newton y estimación de P(48)
_(pendiente)_

### 1.3 Error estimado con el nodo t = 57
_(pendiente)_

### 1.4 Error real y análisis
_(pendiente)_

---

## Pregunta 2 — Peak de la crecida (Vandermonde y Lagrange)

### 2.1 Sistema de Vandermonde
_(pendiente)_

### 2.2 Forma de Lagrange y verificación en t = 2,5
_(pendiente)_

### 2.3 Peak con P₃(t)
_(pendiente)_

### 2.4 Peak con el polinomio de grado 2 y comparación
_(pendiente)_

---

## Pregunta 3 — Tasas de variación (Diferenciación numérica)

### 3.1 Tabla de P′(t) con h = 3 h
_(pendiente)_

### 3.2 P′(78) con h = 1 h
_(pendiente)_

### 3.3 Mayor intensidad en m³/h sobre Talca
_(pendiente)_

### 3.4 Tabla de Q′(t) del río Maule
_(pendiente)_

---

## Pregunta 4 — Volumen evacuado por el Maule (Newton-Cotes por tramos)

### 4.1 Trapecio
_(pendiente)_

### 4.2 Simpson 1/3
_(pendiente)_

### 4.3 Simpson 3/8
_(pendiente)_

### 4.4 Newton-Cotes n = 4
_(pendiente)_

### 4.5 Exceso comparado con Colbún
_(pendiente)_

---

## Pregunta 5 — Volúmenes llovidos sobre Talca y análisis crítico

### 5.1 Volumen total y piscinas olímpicas
_(pendiente)_

### 5.2 Lluvia del 23 y 24 de junio
_(pendiente)_

### 5.3 Relación con el Teorema Fundamental del Cálculo
_(pendiente)_

### 5.4 ¿Qué volumen es más confiable?
_(pendiente)_

---

## Conclusiones
_(pendiente)_

## Reproducibilidad

| Cosa | Versión |
|---|---|
| Python | 3.12.4 |
| numpy | _(completar)_ |
| Comando | `pip install -r requirements.txt` y luego cada script de `src/` |

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---|---|---|---|---|---|
| 1 | Estructura | Claude Opus 5.5 | "Estructura de carpetas parecida a nuestro trabajo anterior" | Estructura de carpetas, CSV de datos y comandos de git | Comparé los CSV con las Tablas 1 y 2 del enunciado |
| 2 | Estructura | Claude Opus 5.5 | "Formato inspirado en nuestro trabajo anterior en el que tuvimos un 7" | Formato del README e informe basado en el parcial anterior | Revisé que se cumplieran los 5 elementos del README y el orden del informe que pide el enunciado |

## Fuentes
- Enunciado del Laboratorio 4 «Sistema frontal de junio 2023 en el Maule», Computación Numérica (INF-321), UCM, diciembre de 2026.
- Material de clases: Interpolación polinomial (Lagrange, Newton y Hermite).
- Datos: ERA5 y GloFAS vía Open-Meteo; superficie de Talca (BCN); capacidad de Colbún (DGA).