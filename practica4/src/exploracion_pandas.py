
import pandas as pd
import re
import json

RUTA_CSV = "../../datos/ventas_online-ruido_100.csv"
RUTA_SALIDA = "../resultados/exploracion.json"

TEMA = "ventas online"
PAREJA = "Cazadores de bandides"
CATEGORICA = "producto"
NUMERICA_1 = "monto_venta"
NUMERICA_2 = "minutos_en_sitio"
COL_TEXTO = "comentario_cliente"

archivo_nombre = RUTA_CSV.split("/")[-1]
seed = 1


# PASO 1
df = pd.read_csv(RUTA_CSV, sep="|")

print(df.columns)

def dimensiones():
    dim = df.shape

    return {
        "filas": int(dim[0]),
        "columnas": int(dim[1])
    }

# PASO 2
def faltantes():

    return {
        "total": int(df.isna().sum().sum()),
        "por_columna": {
            "id": int(df["id"].isna().sum()),
            CATEGORICA: int(df[CATEGORICA].isna().sum()),
            NUMERICA_1: int(df[NUMERICA_1].isna().sum()),
            NUMERICA_2: int(df[NUMERICA_2].isna().sum()),
            "timestamp": int(df["timestamp"].isna().sum()),
            COL_TEXTO: int(df[COL_TEXTO].isna().sum()),
            "email": int(df["email"].isna().sum()),
            "telefono": int(df["telefono"].isna().sum()),
            "direccion": int(df["direccion"].isna().sum())
        }
    }

# PASO 3
def duplicados(filas):
    n = int(df.duplicated(subset=df.columns[:9]).sum())

    return {
        "n_filas_duplicadas": n,
        "porcentaje": (n / filas) * 100 if filas > 0 else 0
    }

#PASO 4
def promedios():
    datos = df[[CATEGORICA, NUMERICA_1]].copy()

    datos[NUMERICA_1] = pd.to_numeric(
        datos[NUMERICA_1], errors="coerce"
    )

    datos[CATEGORICA] = datos[CATEGORICA].str.strip()

    datos = datos.dropna()
    datos = datos[datos[CATEGORICA] != ""]

    prom_categ = (
        datos.groupby(CATEGORICA)[NUMERICA_1]
        .mean()
        .round(2)
        .to_dict()
    )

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

#PASO 5

def val_email():
    patron = "^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$"
    RE_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$")

    correos = df["email"]
    ejemplos = []
    nulos=0
    invalidos =0 
    validos =0
    for c in correos:
        if pd.isna(c):
            nulos += 1
        elif RE_EMAIL.fullmatch(c):
            validos +=1
        else:
            ejemplos.append(c)
            invalidos+=1
    no_nulos= invalidos+validos
    
    return {
        "patron_usado": patron,
        "total_no_nulos": no_nulos,
        "validos": validos,
        "invalidos": invalidos,
        "porcentaje_invalidos": round((invalidos/no_nulos) * 100, 2),
        "ejemplos_invalidos": ejemplos[:5]
    }

#PASO 6



class Dataset:

    def __init__(self, ruta):
        self.ruta = ruta
        dim = dimensiones()
        self.columnas = dim["columnas"]
        self.filas = dim["filas"]

    def dim(self):
        return dimensiones()

    def faltantes(self):
        return faltantes()

    def duplicados(self):
        return duplicados(self.filas)

    def promedios(self):
        return promedios()

    def val_email(self):
        return val_email()


d = Dataset(RUTA_CSV)

resultado = {
    "archivo": archivo_nombre,
    "pareja": PAREJA,
    "seed": seed,

    "dimensiones": d.dim(),

    "faltantes": d.faltantes(),

    "duplicados": d.duplicados(),

    "agrupacion_por_categoria": d.promedios(),

    "validacion_email": d.val_email()
}


with open(RUTA_SALIDA, "w", encoding="utf-8") as f:
    json.dump(resultado, f, indent=2, ensure_ascii=False)

print("Archivo escrito.")
