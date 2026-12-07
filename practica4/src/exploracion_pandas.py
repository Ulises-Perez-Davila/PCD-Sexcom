
import pandas as pd
import re
import json

RUTA_CSV = "../../datos/ventas_online-ruido_100000.csv"
RUTA_SALIDA = "../resultados/exploracion.json"

TEMA = "ventas online"
PAREJA = "Cazadores de bandides"
CATEGORICA = "producto"
NUMERICA_1 = "monto_venta"
NUMERICA_2 = "minutos_en_sitio"
COL_TEXTO = "comentario_cliente"

RUTA_P2 = "../../practica2/resultados/analisis_python.json"

archivo_nombre = RUTA_CSV.split("/")[-1]
seed = 1

# PASO 1
df = pd.read_csv(RUTA_CSV, sep="|")

print(df.columns)

def dimensiones(datos):
    dim = datos.shape

    return {
        "filas": int(dim[0]),
        "columnas": int(dim[1])
    }

# PASO 2
def faltantes(datos):

    return {
        "total": int(datos.isna().sum().sum()),
        "por_columna": {
            "id": int(datos["id"].isna().sum()),
            CATEGORICA: int(datos[CATEGORICA].isna().sum()),
            NUMERICA_1: int(datos[NUMERICA_1].isna().sum()),
            NUMERICA_2: int(datos[NUMERICA_2].isna().sum()),
            "timestamp": int(datos["timestamp"].isna().sum()),
            COL_TEXTO: int(datos[COL_TEXTO].isna().sum()),
            "email": int(datos["email"].isna().sum()),
            "telefono": int(datos["telefono"].isna().sum()),
            "direccion": int(datos["direccion"].isna().sum())
        }
    }

# PASO 3
def duplicados(datos):
    n = int(datos.duplicated().sum())

    return {
        "n_filas_duplicadas": n,
        "porcentaje": round((n / len(datos)) * 100, 2) if len(datos) > 0 else 0
    }

#PASO 4
def promedios(datos):
    columnas = datos[[CATEGORICA, NUMERICA_1]].copy()

    columnas[NUMERICA_1] = pd.to_numeric(
        columnas[NUMERICA_1], errors="coerce"
    )

    columnas = columnas.dropna()

    agrupacion = columnas.groupby(CATEGORICA)[NUMERICA_1]

    prom_categ = agrupacion.mean().round(2).to_dict()
    filas_categ = agrupacion.size().to_dict()

    if not prom_categ:
        return {
            "columna": CATEGORICA,
            "promedio_numerica_1_por_categoria": {},
            "categoria_promedio_mas_alto": None,
            "categoria_promedio_mas_bajo": None
        }

    mayor = max(prom_categ, key=prom_categ.get)
    menor = min(prom_categ, key=prom_categ.get)

    return {
        "columna": CATEGORICA,
        "promedio_numerica_1_por_categoria": prom_categ,

        "categoria_promedio_mas_alto": {
            "valor": mayor,
            "promedio": prom_categ[mayor]
        },

        "categoria_promedio_mas_bajo": {
            "valor": menor,
            "promedio": prom_categ[menor]
        }
    }

#PASO 5 y 6

def val_col_STR(datos, columna, patron):
    RE_EMAIL = re.compile(patron)

    valores = datos[columna]
    ejemplos = []
    nulos = 0
    invalidos = 0
    validos = 0

    for c in valores:
        if pd.isna(c) or str(c).strip() == "":
            nulos += 1
        elif RE_EMAIL.fullmatch(str(c)):
            validos += 1
        else:
            ejemplos.append(str(c))
            invalidos += 1

    no_nulos = invalidos + validos

    return {
        "patron_usado": patron,
        "total_no_nulos": no_nulos,
        "validos": validos,
        "invalidos": invalidos,
        "porcentaje_invalidos": round((invalidos / no_nulos) * 100, 2) if no_nulos > 0 else 0,
        "ejemplos_invalidos": ejemplos[:5]
    }

#PASO 7
def comparacion(datos):
    with open(RUTA_P2, "r", encoding="utf-8") as f:
        recuperado = json.load(f)

    promedio_p2 = recuperado["estadisticas_numerica_1"]["promedio"]

    promedio_p4 = pd.to_numeric(
        datos[NUMERICA_1], errors="coerce"
    ).mean()

    promedio_p2 = round(float(promedio_p2), 2)
    promedio_p4 = round(float(promedio_p4), 2)

    diferencia = round(promedio_p4 - promedio_p2, 2)
    
    return {
        "promedio_numerica_1_p2_python": promedio_p2,
        "promedio_numerica_1_p4_pandas": promedio_p4,
        "diferencia": diferencia,
        "nota": "No hay diferencia entre ambos, obtuvimos el mismo resultado asi que ambos son correctos"
    }


class Dataset:

    def __init__(self, ruta):
        self.ruta = ruta
        self.df = pd.read_csv(ruta, sep="|")
        dim = dimensiones(self.df)
        self.columnas = dim["columnas"]
        self.filas = dim["filas"]

    def dim(self):
        return dimensiones(self.df)

    def faltantes(self):
        return faltantes(self.df)

    def duplicados(self):
        return duplicados(self.df)

    def promedios(self):
        return promedios(self.df)

    def val_col_STR(self, columna, patron):
        return val_col_STR(self.df, columna, patron)

    def comparacion(self):
        return comparacion(self.df)


d = Dataset(RUTA_CSV)

resultado = {
    "archivo": archivo_nombre,
    "pareja": PAREJA,
    "seed": seed,

    "dimensiones": d.dim(),

    "valores_faltantes": d.faltantes(),

    "duplicados": d.duplicados(),

    "agrupacion_por_categoria": d.promedios(),

    "validacion_email": d.val_col_STR("email", r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$"),

    "validacion_telefono": d.val_col_STR("telefono", r"^\d{2}-\d{4}-\d{4}$"),

    "comparacion_con_p2": d.comparacion()
}


with open(RUTA_SALIDA, "w", encoding="utf-8") as f:
    json.dump(resultado, f, indent=2, ensure_ascii=False)

print("Archivo escrito.")

print("Duplicados por ID:", int(d.df["id"].duplicated().sum()))
print("Duplicados por fila:", int(d.df.duplicated().sum()))
