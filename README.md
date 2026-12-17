EQUIPO PROYECTO FINAL

Integrantes: 
1- Fuentes Rosales Isis Jeanell
2- Gonzales Martínez Daniel
3- Noguez Ojeda Ricardo
4- Perez Davila Ulises Alberto

> [!IMPORTANT]
> ## Equipos de proyecto: 4 integrantes
>
> El proyecto final se hace en **equipos de 4 personas**, no en parejas. Lo más
> probable es que se junten **dos parejas de prácticas**.
>
> **Qué tienen que hacer, a más tardar el martes 1 de diciembre:**
>
> 1. Ponerse de acuerdo con otra pareja.
> 2. Escribir en **este README** los **nombres completos de los 4 integrantes,
>    en orden alfabético por apellido**.
> 3. **Los dos repositorios tienen que traer la misma lista de 4 nombres.** La
>    otra pareja escribe los mismos 4 nombres en el README de *su* repositorio.
>    Si la lista aparece en uno solo de los dos, el equipo no queda registrado.
>
> Las **prácticas se siguen entregando en pareja** y en este mismo repositorio;
> esto es solo para el proyecto y la presentación final.

# PCD-Sexcom

> **SEMILLA: 1**

Repositorio destinado para la asignatura de programación para ciencia de datos

EQUIPO: Los cazadores de bandides

TEMA: Ventas online

SEED: 1

Integrantes: 
1- Perez Davila Ulises Alberto

2- Fuentes Rosales Isis Jeanell

Practica 1:

Se hizo un analisis breve y concreto de los datos proporcionados (ventas_online-ruido_100000.csv), usando manejo de archivos y las funciones sum(), min() y max(), dejando los resultados en
un archivo con nombre 'resumen.txt'

Practica 2:

Se observo que al no tener estandarizada la columna de categoria se obtuvieron mas de una categoria con el mismo nombre pero escrita distinta, por esa razon cuando sacamos el promedio por categoria donde CAMARA y camara tienen distintos valores.

Practica 4:

Al revisar la cantidad de filas de la categoria mas alta y baja pudimos notar que hay mas filas en la columna alta que la baja, a pesar de estar divida entre mas fue mas grande, lo cual es interesante porque nos dice que el valor individual es lo suficientemente alto para lograr esto. Y con esto podemos decir que la cantidad de registros no significa mayor o menor promedio.

Practica 5:
Analizando los promedios limpios por categoria pudimos notar que el ranking cambio y se estabilizo por completo, quedando Teclado como la mas alta ($1,200.59) y Audifonos como la mas baja ($1,157.68). A pesar de haber eliminado casi el 11% de los registros por ruido y valores extremos, la diferencia entre todas las categorias se volvio minima, lo cual es interesante porque nos dice que los problemas que veiamos en practicas anteriores venian de los errores de captura y no del valor real de los productos. Con esto podemos decir que limpiar y estandarizar los datos es indispensable para que los promedios reflejen la realidad del dataset.

Tratamiento de valores nulos:
Criterio: Se eliminaron únicamente las filas irrecuperables con más de 3 columnas vacías (evaluando las 9 columnas originales). En las filas conservadas, se imputó con la mediana en las variables numéricas (para evitar el sesgo de valores extremos) y con la moda en la variable categórica.
Filas afectadas: Se eliminaron 18 filas por exceso de nulos, y se imputaron 3,857 valores en monto_venta, 3,804 valores en minutos_en_sitio y 3,677 valores en producto.
Tratamiento de outliers y punto decimal recorrido:
Criterio: Primero se rescataron los valores capturados con el punto decimal recorrido una posición a la derecha (valores mayores a media + 5 desviaciones estandar, dividiéndolos entre 10 y redondeando a 2 decimales. Posteriormente, se eliminaron las filas que cayeron fuera de 3 desviaciones estándar muestrales.
Filas afectadas: Se corrigió el punto decimal en 151 filas de monto_venta y 119 filas de minutos_en_sitio (270 en total). Luego, se eliminaron 4,405 filas por outliers en monto_venta y 3,522 filas por outliers en minutos_en_sitio (7,927 filas eliminadas en total).
Tratamiento de fechas ambiguas y formatos mixtos:
Criterio: Se tradujeron primero las fechas en español mediante expresiones regulares y se aplicó pd.to_datetime(..., format="mixed", errors="coerce") para parsear los distintos formatos al estándar YYYY-MM-DD HH:MM:SS. Para las fechas numéricas ambiguas donde tanto el día como el mes son menor o igual a 12, se mantuvo el criterio por defecto de pandas (dayfirst=False, formato estadounidense MM-DD-YYYY, mes primero).
Filas afectadas: Se estandarizaron y corrigieron 9,617 filas en la columna timestamp (incluyendo los formatos mixtos y ambiguos).

📦 **Aviso:** ya está disponible su dataset en `datos/` — `ventas_online-ruido_100.csv` (para pruebas rápidas) y `ventas_online-ruido_100000.csv` (el dataset real para sus prácticas). ¡Ya pueden empezar!

---

## Observaciones del profesor

### Práctica 6 — evaluación (16-dic-2026)

**Calificación: 0 / 100**

Entregada el **20-Sep-2026 a las 00:37**, dentro del plazo (la entrega cerraba el lun 15-dic), así que no lleva penalización por retraso.

**Lo que destaca:** La práctica 5 que sí entregaron salió en 100, con la corrección del accessor `.str` que les había costado puntos en la P4 ya aplicada. Eso es lo que cuenta para su Evaluación 3.

**Observaciones:**

1. **No hubo entrega de la práctica 6.** La carpeta `practica6/` sigue con el commit del andamiaje inicial del 20-sep: no está `eda_matplotlib.py`, ni `eda_estadisticas.json`, ni ninguna de las cuatro figuras.
2. **Al ser opcional, este 0 no les resta.** Su Evaluación 3 se calcula con la presentación del proyecto y con la P5, que entregaron completa y en 100. El 0 queda solo como constancia de que la P6 no se entregó.
3. Si les sirve para el proyecto: ya tienen el `ventas_online-limpio.csv` de la P5, que es justo el insumo de esta práctica. Las cuatro figuras del enunciado —histograma con la media, boxplot por categoría, tendencia por mes y hora, y scatter con el coeficiente— son material que se usa tal cual en una presentación.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 0 | 6 |
| Requisitos de Git (3+ commits, rama integrada) | 0 | 7 |
| Requisitos de código (4 funciones, matplotlib, sin seaborn) | 0 | 9 |
| Encabezado del JSON: archivo, pareja, seed | 0 | 4 |
| Las cuatro figuras (nombre literal y > 20 KB) | 0 | 18 |
| `n_filas` (coincide con su propio CSV limpio) | 0 | 4 |
| `estadisticas_numerica_1` (8 números + sesgo) | 0 | 12 |
| `estadisticas_numerica_2` (8 números + sesgo) | 0 | 10 |
| `outliers_iqr` (método IQR en las dos numéricas) | 0 | 12 |
| `correlacion` (Pearson e interpretación) | 0 | 8 |
| `tendencia_temporal` (mes, día y hora) | 0 | 7 |
| `variables_derivadas` | 0 | 3 |
| **Total** | **0** | **100** |

### Práctica 5 — evaluación (16-dic-2026)

**Calificación: 100 / 100**

Entregada el **13-dic-2026 a las 22:01**, dentro del plazo (la entrega cerraba el lun 15-dic), así que no lleva penalización por retraso.

**Práctica correcta.** Los 14 criterios salieron completos: el resultado coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y valores numéricos dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** Práctica correcta en los catorce criterios, con 12 funciones y el CSV pasando las once verificaciones. Y esta vez sí usaron pandas vectorizado en vez del bucle fila por fila que les costó puntos en la P4: la corrección se nota.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los 3 entregables | 8 | 8 |
| Requisitos de Git (3+ commits, rama integrada) | 8 | 8 |
| Requisitos de código (5 funciones, pandas) | 8 | 8 |
| Encabezado de la bitácora | 4 | 4 |
| El `{tema}-limpio.csv` releído y verificado | 16 | 16 |
| `filas_entrada` / `filas_salida` y que las cuentas cuadren | 6 | 6 |
| `duplicados` | 3 | 3 |
| `categorica` (paso 2) | 7 | 7 |
| `formatos_fecha` (paso 3) | 7 | 7 |
| `formatos_telefono` (paso 4) | 6 | 6 |
| `emails` (paso 5) | 4 | 4 |
| `outliers` (pasos 6 y 7) | 10 | 10 |
| `valores_faltantes` (paso 8) | 6 | 6 |
| `agrupacion_datos_limpios` (paso 9) | 7 | 7 |
| **Total** | **100** | **100** |

### Práctica 4 — evaluación (9-dic-2026)

**Calificación: 94 / 100**

Entregada el **6-dic-2026 a las 23:43**, dentro del plazo (la entrega cerraba el mar 8-dic), así que no lleva penalización por retraso.

**Lo que destaca:** 13 funciones, la factorización más limpia del grupo: `val_col_STR()` es una sola función parametrizada por el patrón y la reutilizan para email y teléfono, en vez de copiarla dos veces. Todos los números salieron exactos, incluido el tratamiento de nulos, que es donde más gente se tropieza.

**Criterios cubiertos al 100 %:** Nombres exactos de los entregables; Requisitos de Git (3+ commits, rama integrada); Encabezado del JSON: archivo, pareja, seed; `dimensiones` (separador `|` correcto); `valores_faltantes` (total y por columna); `duplicados`; `agrupacion_por_categoria` (`groupby`); `validacion_email` (regex con `.str`); `validacion_telefono` (regex con `.str`); `comparacion_con_p2`.

**Observaciones:**

1. El cálculo está bien y los conteos son correctos, pero la forma no es la que pedía el enunciado: hay que arreglarlo porque de la P5 en adelante se vuelve a revisar.
2. En `val_col_STR()` (`practica4/src/exploracion_pandas.py`, línea 113) la validación es un `for c in valores:` que llama a `RE_EMAIL.fullmatch(str(c))` **fila por fila** — 103,000 llamadas en Python. El enunciado lo prohíbe en negrita: *"las validaciones con regex van con el accessor `.str` sobre la columna, no con un `for` que llame a `re.search` fila por fila"*.
3. La versión vectorizada es casi la misma función y cabe en tres líneas: `no_nulos = datos[columna].dropna()`, luego `mask = no_nulos.str.fullmatch(patron)`, y de ahí `validos = mask.sum()`, `invalidos = (~mask).sum()` y `ejemplos = no_nulos[~mask].head(5).tolist()`. El `dropna()` de la primera línea es lo que hace innecesario su `if pd.isna(c)`, y además es del orden de cien veces más rápido.
4. No es un detalle de estilo: el accessor `.str` aplicado a la columna entera era el contenido que se evaluaba en esta práctica, así que pierden la mitad del criterio de código.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 8 | 8 |
| Requisitos de Git (3+ commits, rama integrada) | 8 | 8 |
| Requisitos de código (3 funciones, pandas) | 6 | 12 |
| Encabezado del JSON: archivo, pareja, seed | 6 | 6 |
| `dimensiones` (separador `|` correcto) | 6 | 6 |
| `valores_faltantes` (total y por columna) | 10 | 10 |
| `duplicados` | 6 | 6 |
| `agrupacion_por_categoria` (`groupby`) | 12 | 12 |
| `validacion_email` (regex con `.str`) | 14 | 14 |
| `validacion_telefono` (regex con `.str`) | 12 | 12 |
| `comparacion_con_p2` | 6 | 6 |
| **Total** | **94** | **100** |

### Práctica 3 — evaluación (16-nov-2026)

**Calificación: 100 / 100**

Entregada el **13-nov-2026 a las 21:08**, dentro del plazo (la entrega cerraba el vie 13-nov), así que no lleva penalización por retraso.

**Práctica correcta.** Los 9 criterios salieron completos: el resultado coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y valores numéricos dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** La entrega más elaborada en diseño: una clase `Dataset` con `__len__` y `__str__` implementados, 14 funciones y una `lambda`. Implementar los métodos especiales no se pedía; es trabajo de más y bien hecho.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 8 | 8 |
| Requisitos de Git (3+ commits, rama integrada) | 8 | 8 |
| Requisitos de código (NumPy, sin pandas) | 12 | 12 |
| Encabezado del JSON: archivo, pareja, seed | 6 | 6 |
| `numerica_1` (8 estadísticos) | 20 | 20 |
| `numerica_2` (8 estadísticos) | 16 | 16 |
| `outliers_numerica_1` (±3 desviaciones) | 12 | 12 |
| `outliers_numerica_2` (±3 desviaciones) | 10 | 10 |
| `benchmark` (NumPy vs bucle puro) | 8 | 8 |
| **Total** | **100** | **100** |
### Práctica 2 — evaluación (27-oct-2026)

**Calificación: 100 / 100**

Entregada el **26-oct-2026 a las 18:40**, dentro del plazo (la entrega cerraba el lun 26-oct), así que no lleva penalización por retraso.

**Práctica correcta.** Los doce criterios salieron completos: el JSON coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y promedios dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** **21 funciones, 9 `lambda` y la clase `Dataset` opcional**, además de una función `percentil()` propia. Trabajaron con una rama por integrante (`isis`, `ulises`), las dos integradas a `main`. Vienen de 83 en P1.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 10 | 10 |
| Requisitos de Git (3+ commits, rama integrada) | 8 | 8 |
| Requisitos de código (5 funciones, `lambda`, `map`/`filter`) | 12 | 12 |
| Encabezado del JSON: archivo, pareja, seed | 6 | 6 |
| `valores_unicos_categorica` | 10 | 10 |
| `conteo_por_categoria` | 10 | 10 |
| `categoria_mas_frecuente` | 6 | 6 |
| `top_3_categorias` | 8 | 8 |
| `estadisticas_numerica_1` (con mediana) | 12 | 12 |
| `estadisticas_numerica_2` (con mediana) | 8 | 8 |
| `promedio_por_categoria` | 6 | 6 |
| `filtrado` (percentil 90) | 4 | 4 |
| **Total** | **100** | **100** |

### 13-oct-2026 — Correcciones de la Práctica 1

**Calificación de P1: 83 → 90 / 100.**

**Corrigieron sus dos observaciones** (commit del 9-oct):

1. El conteo de filas ya es correcto: 103000. El bug era que quitaban la cabecera dos veces
   (con `lineas[1:]` y otra vez con `len(filas) - 1`).
2. La columna numérica ya es **`monto_venta`**: 98866 válidos, mínimo -14634.3 y máximo
   200325.6.

Los dos coinciden exacto con la solución de referencia.

Un detalle menor que no afecta la calificación: en `Pareja:` sigue el nombre del equipo en
vez de los nombres de los integrantes.

**Cómo se aplicó el reconocimiento.** Nueve de los diez equipos que tenían observaciones las atendieron entre el 8 y el 12 de octubre. A quien corrigió y tenía 90 o más, su práctica queda en **99**; a quien tenía menos de 90, en **90**. El 100 se reserva para quien entregó bien desde la primera vez. En la tabla de calificaciones del curso su celda aparece como `anterior/vigente`: el primer número es la entrega original y **el segundo es el que cuenta**.

### Práctica 1 — evaluación (8-oct-2026, 00:51 h)

**Calificación: 83 / 100**

Entregada el **6-oct-2026 a las 17:34**, dentro del plazo (la entrega cerraba el mar 6-oct), así que no lleva penalización por retraso.

**Criterios cubiertos al 100%:** Estructura del monorepo (6/6); Nombres exactos de los entregables; Requisitos de Git (3+ commits, rama mergeada); Python puro (sin `csv` ni `pandas`, lectura con `open`); Formato del `resumen.txt` (encabezado y secciones); Encabezado: Archivo, Pareja, Seed; Primeras 5 filas (separadas con barra y espacios); Columna categórica (nombre, únicos, más frecuente); Calidad de datos (celdas vacías).

**Observaciones:**

1. El conteo de filas es incorrecto: reportan 102999 y son 103000.
2. La columna numérica que pide P1 es la `numerica_1` de su tema, **`monto_venta`**, no `minutos_en_sitio`.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Estructura del monorepo (6/6) | 8 | 8 |
| Nombres exactos de los entregables | 10 | 10 |
| Requisitos de Git (3+ commits, rama mergeada) | 10 | 10 |
| Python puro (sin `csv` ni `pandas`, lectura con `open`) | 8 | 8 |
| Formato del `resumen.txt` (encabezado y secciones) | 9 | 9 |
| Encabezado: Archivo, Pareja, Seed | 10 | 10 |
| Dimensiones: filas, columnas, nombres | 6 | 10 |
| Primeras 5 filas (separadas con barra y espacios) | 5 | 5 |
| Columna categórica (nombre, únicos, más frecuente) | 12 | 12 |
| Columna numérica_1 (nombre, válidos, mín, máx) | 0 | 13 |
| Calidad de datos (celdas vacías) | 5 | 5 |
| **Total** | **83** | **100** |

### 26-sep-2026

**Estatus:** 6/6 de la estructura esperada.

Siguen con la estructura completa, sin pendientes.

### 23-sep-2026

**Estatus:** 6/6 de la estructura esperada.

Siguen con la estructura completa, sin pendientes.

📖 **Práctica 1 ya está disponible.** La encontrarán en `labs/P1/P1_setup_reconocimiento.md`, dentro del repositorio del profesor: https://github.com/ESCOMLCD/pcd202701/blob/main/labs/P1/P1_setup_reconocimiento.md — léanla completa antes de empezar a programar, ahí está todo lo que deben hacer, el formato exacto de `resumen.txt` y la fecha de entrega (mar 6-oct).

### 22-sep-2026

**Estatus:** 6/6 de la estructura esperada.

Siguen con la estructura completa, sin pendientes.
