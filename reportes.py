# reportes.py
import csv
import os
from datetime import datetime
from miembros import cargar_miembros

REPORTE_FIELDS = ["miembro_id","nombre","total_asistencias","minutos_entrenados","calorias_totales","tipo_entrenamiento"]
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

def mes_y_anio_de_fecha(fecha_str):
    try:
        d = datetime.fromisoformat(fecha_str).date()
        return d.month, d.year
    except Exception:
        return None, None

def generar_reporte(mes: int, anio: int, ruta_salida: str):
    miembros = cargar_miembros()
    asistencias = leer_csv("asistencias.csv")
    entrenamientos = leer_csv("entrenamientos.csv")

    filas_reporte = []
    for m in miembros:
        mid = m.get("miembro_id")
        nombre = m.get("nombre","")
        # contar asistencias en mes/año
        total_asist = 0
        for a in asistencias:
            if a.get("miembro_id") != mid:
                continue
            f = a.get("fecha","")
            mm, yy = mes_y_anio_de_fecha(f)
            if mm == mes and yy == anio:
                total_asist += 1
        # sumar minutos y calorías y agrupar tipos
        minutos = 0
        calorias = 0
        tipos = {}
        for e in entrenamientos:
            if e.get("miembro_id") != mid:
                continue
            f = e.get("fecha","")
            mm, yy = mes_y_anio_de_fecha(f)
            if mm == mes and yy == anio:
                try:
                    minutos += int(e.get("duracion_min","0") or 0)
                    calorias += int(e.get("calorias_estimadas","0") or 0)
                except Exception:
                    pass
                t = e.get("tipo","").upper()
                tipos[t] = tipos.get(t, 0) + int(e.get("duracion_min","0") or 0)
        tipo_entrenamiento = ";".join([f"{k}:{v}min" for k,v in tipos.items()]) if tipos else ""
        filas_reporte.append({
            "miembro_id": mid,
            "nombre": nombre,
            "total_asistencias": str(total_asist),
            "minutos_entrenados": str(minutos),
            "calorias_totales": str(calorias),
            "tipo_entrenamiento": tipo_entrenamiento
        })
    escribir_csv(ruta_salida, filas_reporte, REPORTE_FIELDS)
    return ruta_salida
