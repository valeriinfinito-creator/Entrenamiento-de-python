# asistencias.py
import csv
import os
from datetime import datetime, date
from miembros import buscar_miembro_por_id

ASISTENCIAS_CSV = "asistencias.csv"
ASISTENCIAS_FIELDS = ["asistencia_id","miembro_id","nombre","fecha","hora","tipo"]
ENCODING = "utf-8"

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

def ahora_hora_str():
    return datetime.now().time().replace(microsecond=0).isoformat()

def cargar_asistencias():
    return leer_csv(ASISTENCIAS_CSV)

def guardar_asistencias(filas):
    escribir_csv(ASISTENCIAS_CSV, filas, ASISTENCIAS_FIELDS)

def registrar_asistencia(miembro_id, tipo):
    miembro = buscar_miembro_por_id(miembro_id)
    if not miembro:
        raise ValueError("Miembro no encontrado")
    if miembro.get("estado") != "ACTIVO":
        raise ValueError("Miembro INACTIVO: no puede registrar asistencia")
    filas = cargar_asistencias()
    nueva_id = generar_id(filas, "asistencia_id")
    registro = {
        "asistencia_id": nueva_id,
        "miembro_id": miembro_id,
        "nombre": miembro.get("nombre",""),
        "fecha": hoy_str(),
        "hora": ahora_hora_str(),
        "tipo": tipo
    }
    filas.append(registro)
    guardar_asistencias(filas)
    return registro

def historial_por_miembro(miembro_id):
    filas = cargar_asistencias()
    return [f for f in filas if f.get("miembro_id") == miembro_id]
