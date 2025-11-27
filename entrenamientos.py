# entrenamientos.py
import csv
import os
from datetime import date, datetime
from miembros import buscar_miembro_por_id

ENTREN_CSV = "entrenamientos.csv"
ENTREN_FIELDS = ["entrenamiento_id","miembro_id","fecha","duracion_min","tipo","calorias_estimadas"]
ENCODING = "utf-8"

MULTIPLICADORES = {
    "CARDIO": 8,
    "FUERZA": 5,
    "HIIT": 12,
    "ESTIRAMIENTO": 3
}

def leer_csv(ruta):
    if not os.path.exists(ruta):
        return []
    with open(ruta, newline="", encoding=ENCODING) as f:
        return list(csv.DictReader(f))

def escribir_csv(ruta, filas, fieldnames):
    folder = os.path.dirname(ruta)
    if folder and not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)
    with open(ruta, "w", newline="", encoding=ENCODING) as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in filas:
            writer.writerow(row)

def generar_id(filas, campo_id):
    ids = []
    for r in filas:
        v = r.get(campo_id, "")
        try:
            ids.append(int(v))
        except Exception:
            continue
    return str(max(ids) + 1) if ids else "1"

def hoy_str():
    return date.today().isoformat()

def mes_y_anio(fecha_str):
    try:
        d = datetime.fromisoformat(fecha_str).date()
        return d.month, d.year
    except Exception:
        return None, None

def cargar_entrenamientos():
    return leer_csv(ENTREN_CSV)

def guardar_entrenamientos(filas):
    escribir_csv(ENTREN_CSV, filas, ENTREN_FIELDS)

def calcular_calorias(tipo, duracion_min):
    factor = MULTIPLICADORES.get(tipo.upper())
    if factor is None:
        raise ValueError("Tipo de entrenamiento inválido")
    return int(factor * int(duracion_min))

def registrar_entrenamiento(miembro_id, duracion_min, tipo):
    miembro = buscar_miembro_por_id(miembro_id)
    if not miembro:
        raise ValueError("Miembro no encontrado")
    if miembro.get("estado") != "ACTIVO":
        raise ValueError("Miembro INACTIVO: no puede registrar entrenamiento")
    filas = cargar_entrenamientos()
    ent_id = generar_id(filas, "entrenamiento_id")
    fecha = hoy_str()
    calorias = calcular_calorias(tipo, duracion_min)
    registro = {
        "entrenamiento_id": ent_id,
        "miembro_id": miembro_id,
        "fecha": fecha,
        "duracion_min": str(duracion_min),
        "tipo": tipo.upper(),
        "calorias_estimadas": str(calorias)
    }
    filas.append(registro)
    guardar_entrenamientos(filas)
    return registro
