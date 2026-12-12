# El temporal — Lluvia en Talca y crecida del Maule, junio 2023
Interpolación, diferenciación e integración numérica aplicadas a datos reales del sistema frontal que afectó al Maule entre el 22 y el 26 de junio de 2023.

## Autoría
- Catalina Ibañez
- Carlos Granda

Computación Numérica (INF-321), Sección 2, Ingeniería Civil Informática, UCM, 2026

## Datos
- `data/lluvia_talca.csv`: lluvia acumulada en Talca cada 3 h, del 22 al 25 de junio (ERA5). Falta el dato de t = 48 h.
- `data/lluvia_talca_horaria_Extra.csv`: lecturas horarias P(77) y P(79).
- `data/caudal_maule.csv`: caudal medio diario del Maule cerca de Constitución, del 15 de junio al 15 de julio (GloFAS).

## Requisitos
- Python (3.12.4 o superior)
- Instalar dependencias:
```
pip install -r requirements.txt
```

## Ejecución
Desde la carpeta raíz del proyecto:
```
python src/p1_newton.py
python src/p2_vandermonde_lagrange.py
python src/p3_derivacion.py
python src/p4_integracion.py
python src/p5_volumenes.py
```

| Script | Qué resuelve |
|---|---|
| `p1_newton.py` | Diferencias divididas y reconstrucción de P(48) |
| `p2_vandermonde_lagrange.py` | Polinomio del caudal y peak de la crecida |
| `p3_derivacion.py` | Intensidad de lluvia P′(t) y variación del caudal Q′(t) |
| `p4_integracion.py` | Volumen del Maule con Trapecio, Simpson 1/3, 3/8 y n = 4 |
| `p5_volumenes.py` | Volumen llovido sobre Talca y lluvia diaria |

## Estructura
```
computacionnumerica_lab4_carlosgranda_catalinaibanez/
├─ data/         # Tablas 1 y 2 del enunciado en CSV
├─ src/          # un script por pregunta
├─ results/      # tablas y gráficos generados
├─ informe.md    # análisis completo
├─ readme.md     # este mismo archivo
└─ requirements.txt
```

## Resultado resumido

| Pregunta | Resultado |
|---|---|
| P1 — Dato perdido | P(48) ≈ 82.9100 mm con Newton grado 4 (real: 82.4 mm, error relativo 0.62 %) |
| P2 — Peak de la crecida | t* = 2.4419 días → 24 de junio, 10:36 GMT, con Q ≈ 5764.30 m³/s |
| P3 — Mayor intensidad | 4.5000 mm/h en t = 78 h (≈ 1 044 000 m³/h sobre Talca) |
| P4 — Volumen del Maule (Simpson 1/3) | 2666.1292 Mm³; exceso de 2388.1113 Mm³ ≈ 154.67 % de Colbún |
| P5 — Lluvia total en Talca | 36 145 600 m³ ≈ 14 458 piscinas olímpicas |

## Herramientas de IA utilizadas
- Claude Opus 5.5 (Anthropic): guía paso a paso para la Pregunta 1 (diferencias divididas y Newton) y la Pregunta 2 (Vandermonde, Lagrange y peak) y organización del repositorio con ramas.
- Gemini Hydrogen 4 (Google): plantilla del `.gitignore`, funciones de lectura y guardado de CSV en la Pregunta 3, explicación del Teorema Fundamental del Cálculo en la P5.3, scripts de los gráficos de P3, P4 y P5 en `results/` y verificación de los resultados de P3, P4 y P5 con NumPy.

El detalle de cada prompt está en [informe.md](informe.md).

## Uso
Trabajo académico para la asignatura INF-321, Computación Numérica UCM. Solo uso educativo.