# miembros.py
import csv
import os
from datetime import date, datetime, timedelta

MIEMBROS_CSV = "miembros.csv"
MIEMBROS_FIELDS = [
    "miembro_id","nombre","documento","telefono","correo",
    "plan","fecha_inicio","fecha_fin_plan","estado"
]
ENCODING = "utf-8"

#utilidades locales de CSV y fechas 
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

def fecha_from_str(s):
    return datetime.fromisoformat(s).date()

def sumar_30_dias(fecha_str):
    try:
        d = fecha_from_str(fecha_str) if fecha_str else date.today()
    except Exception:
        d = date.today()
    return (d + timedelta(days=30)).isoformat()

def es_fecha_pasada(fecha_str):
    try:
        return fecha_from_str(fecha_str) < date.today()
    except Exception:
        return False

#funciones principales
def cargar_miembros():
    return leer_csv(MIEMBROS_CSV)

def guardar_miembros(filas):
    escribir_csv(MIEMBROS_CSV, filas, MIEMBROS_FIELDS)

def registrar_miembro(nombre, documento, telefono, correo, plan):
    filas = cargar_miembros()
    nuevo_id = generar_id(filas, "miembro_id")
    inicio = hoy_str()
    fin = sumar_30_dias(inicio)  # por defecto 30 días
    nuevo = {
        "miembro_id": nuevo_id,
        "nombre": nombre,
        "documento": documento,
        "telefono": telefono,
        "correo": correo,
        "plan": plan,
        "fecha_inicio": inicio,
        "fecha_fin_plan": fin,
        "estado": "ACTIVO"
    }
    filas.append(nuevo)
    guardar_miembros(filas)
    return nuevo

def listar_miembros(filtro_estado=None):
    filas = cargar_miembros()
    if filtro_estado:
        return [f for f in filas if f.get("estado") == filtro_estado]
    return filas

def buscar_miembro_por_id(miembro_id):
    filas = cargar_miembros()
    for f in filas:
        if f.get("miembro_id") == miembro_id:
            return f
    return None

def actualizar_miembro(miembro_id, cambios):
    filas = cargar_miembros()
    mod = False
    for f in filas:
        if f.get("miembro_id") == miembro_id:
            f.update(cambios)
            mod = True
            break
    if mod:
        guardar_miembros(filas)
    return mod

def actualizar_estados_por_fecha():
    filas = cargar_miembros()
    mod = False
    for f in filas:
        fin = f.get("fecha_fin_plan") or ""
        if not fin:
            continue
        if es_fecha_pasada(fin):
            if f.get("estado") != "INACTIVO":
                f["estado"] = "INACTIVO"
                mod = True
        else:
            if f.get("estado") != "ACTIVO":
                f["estado"] = "ACTIVO"
                mod = True
    if mod:
        guardar_miembros(filas)

def renovar_plan(miembro_id):
    f = buscar_miembro_por_id(miembro_id)
    if not f:
        return False
    nueva_fin = sumar_30_dias(f.get("fecha_fin_plan"))
    cambios = {"fecha_fin_plan": nueva_fin, "estado": "ACTIVO"}
    return actualizar_miembro(miembro_id, cambios)
