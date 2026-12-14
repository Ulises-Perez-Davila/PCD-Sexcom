import pandas as pd
import re
import json

RUTA_CSV = "../../datos/ventas_online-ruido_100000.csv"
RUTA_SALIDA_CSV = "../resultados/ventas_online-limpio.csv"
RUTA_SALIDA_JSON = "../resultados/log_limpieza.json"

TEMA = "ventas_online"
PAREJA = "Cazadores de bandides"
CATEGORICA = "producto"
NUMERICA_1 = "monto_venta"
NUMERICA_2 = "minutos_en_sitio"
COL_TEXTO = "comentario_cliente"

archivo_entrada = RUTA_CSV.split("/")[-1]
archivo_salida = RUTA_SALIDA_CSV.split("/")[-1]
seed = 1

MESES = {
    "enero": "01", "febrero": "02", "marzo": "03", "abril": "04",
    "mayo": "05", "junio": "06", "julio": "07", "agosto": "08",
    "septiembre": "09", "octubre": "10", "noviembre": "11", "diciembre": "12",
}
PATRON_ESPANOL = re.compile(r"^\s*(\d{1,2})\s+de\s+(\w+)\s+de\s+(\d{4})\s*$", re.IGNORECASE)


# PASO 1
def eliminar_duplicados(datos):
    n_antes = len(datos)
    datos = datos.drop_duplicates().reset_index(drop=True)
    n_eliminados = n_antes - len(datos)
    return datos, {
        "n_eliminados": int(n_eliminados)
    }


# PASO 2
def estandarizar_categorica(datos):
    antes = datos[CATEGORICA].copy()
    datos[CATEGORICA] = datos[CATEGORICA].str.strip().str.title()
    cambiaron = int(((antes != datos[CATEGORICA]) & antes.notna()).sum())
    return datos, {
        "columna": CATEGORICA,
        "n_valores_estandarizados": cambiaron,
        "problemas_corregidos": ["MAYUSCULAS", "minusculas", "espacios extra"]
    }


def traducir_mes_espanol(valor):
    if not isinstance(valor, str):
        return valor
    m = PATRON_ESPANOL.match(valor)
    if m is None:
        return valor
    dia, mes, anio = m.groups()
    numero_mes = MESES.get(mes.lower())
    if numero_mes is None:
        return valor
    return f"{anio}-{numero_mes}-{dia.zfill(2)}"


# PASO 3
def corregir_fechas(datos):
    antes = datos["timestamp"].copy()
    traducidas = datos["timestamp"].apply(traducir_mes_espanol)
    fechas_dt = pd.to_datetime(traducidas, format="mixed", errors="coerce")
    datos["timestamp"] = fechas_dt.dt.strftime("%Y-%m-%d %H:%M:%S")
    corregidas = int(((antes != datos["timestamp"]) & antes.notna() & datos["timestamp"].notna()).sum())

    return datos, {
        "n_fechas_corregidas": corregidas,
        "formato_destino": "YYYY-MM-DD HH:MM:SS",
        "formatos_encontrados": [
            "DD/MM/YYYY HH:MM",
            "MM-DD-YYYY",
            "DD de mes de YYYY",
            "YYYYMMDD",
            "DD-MM-YY HH:MM:SS"
        ]
    }


# PASO 4
def corregir_telefonos(datos):
    antes = datos["telefono"].copy()
    solo_digitos = datos["telefono"].str.replace(r"\D", "", regex=True)
    validos_10 = solo_digitos.where(solo_digitos.str.len() >= 10).str[-10:]
    formateados = (
        validos_10.str.slice(0, 2) + "-" +
        validos_10.str.slice(2, 6) + "-" +
        validos_10.str.slice(6, 10)
    )

    datos["telefono"] = formateados
    cambiados = int((antes.fillna("") != datos["telefono"].fillna("")).sum())

    return datos, {
        "n_telefonos_corregidos": cambiados,
        "formato_destino": "XX-XXXX-XXXX",
        "formatos_encontrados": [
            "solo digitos",
            "con espacios",
            "+52 prefijo",
            "(XX) XXXX-XXXX",
            "truncado"
        ]
    }


# PASO 5: Marcar los correos
def marcar_emails(datos):
    patron = r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$"
    no_nulos = datos["email"].dropna().astype(str)
    mask_validos = datos["email"].astype(str).str.fullmatch(patron) & datos["email"].notna()
    datos["email_valido"] = mask_validos
    mask_no_nulos = no_nulos.str.fullmatch(patron)
    invalidos = int((~mask_no_nulos).sum())
    return datos, {
        "n_emails_invalidos_marcados": invalidos,
        "columna_agregada": "email_valido"
    }


# PASO 6
def corregir_punto_decimal(datos):
    datos[NUMERICA_1] = pd.to_numeric(datos[NUMERICA_1], errors="coerce")
    datos[NUMERICA_2] = pd.to_numeric(datos[NUMERICA_2], errors="coerce")

    conteos = {}
    for col in [NUMERICA_1, NUMERICA_2]:
        umbral = datos[col].mean() + 5 * datos[col].std()
        sospechosos = (datos[col] > umbral).fillna(False)
        conteos[col] = int(sospechosos.sum())
        datos.loc[sospechosos, col] = (datos.loc[sospechosos, col] / 10).round(2)

    return datos, conteos

class DatasetLimpieza:

    def __init__(self, ruta):
        self.ruta = ruta
        self.df = pd.read_csv(ruta, sep="|")
        self.filas_entrada = int(len(self.df))

    def ejecutar_pipeline(self):
        self.df, log_dup = eliminar_duplicados(self.df)
        
        self.df, log_cat = estandarizar_categorica(self.df)
        
        self.df, log_fec = corregir_fechas(self.df)
       
        self.df, log_tel = corregir_telefonos(self.df)
        
        self.df, log_ema = marcar_emails(self.df)

        self.df, dec_corregidos = corregir_punto_decimal(self.df)


        return {
            "archivo_entrada": archivo_entrada,
            "archivo_salida": archivo_salida,
            "pareja": PAREJA,
            "seed": seed,
            "filas_entrada": self.filas_entrada,
            "filas_salida": int(len(self.df)),
            "duplicados": log_dup,
            "formatos_fecha": log_fec,
            "formatos_telefono": log_tel,
            "emails": log_ema,
            "categorica": log_cat,
            "outliers": {
                "estrategia": "eliminar valores fuera de +-3 desviaciones estandar despues de corregir puntos decimales",
                "numerica_1": {
                    "n_puntos_decimales_corregidos": dec_corregidos[NUMERICA_1],
                },
                "numerica_2": {
                    "n_puntos_decimales_corregidos": dec_corregidos[NUMERICA_2],
                }
            },
        }


limpiador = DatasetLimpieza(RUTA_CSV)
limpieza = limpiador.ejecutar_pipeline()
limpiador.df.to_csv(RUTA_SALIDA_CSV, index=False)

with open(RUTA_SALIDA_JSON, "w", encoding="utf-8") as f:
    json.dump(limpieza, f, indent=2, ensure_ascii=False)
print("Limpieza completada. Archivos escritos.")
print("Filas entrada:", limpieza["filas_entrada"])
print("Filas salida :", limpieza["filas_salida"])