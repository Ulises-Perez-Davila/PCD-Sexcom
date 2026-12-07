
import pandas as pd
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


d = Dataset(RUTA_CSV)

resultado = {
    "archivo": archivo_nombre,
    "pareja": PAREJA,
    "seed": seed,

    "dimensiones": d.dim(),
    "faltantes": d.faltantes(),
    "duplicados": d.duplicados()
}


with open(RUTA_SALIDA, "w", encoding="utf-8") as f:
    json.dump(resultado, f, indent=2, ensure_ascii=False)

print("Archivo escrito.")
