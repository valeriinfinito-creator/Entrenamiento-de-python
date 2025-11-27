# pagos.py
import csv
import os
from datetime import datetime, date
from miembros import renovar_plan, buscar_miembro_por_id

PAGOS_CSV = "pagos.csv"
PAGOS_FIELDS = ["pago_id","miembro_id","nombre","monto","fecha_pago","mes_pagado","año","metodo"]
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

def mes_y_anio_de_fecha(fecha_str):
    try:
        d = datetime.fromisoformat(fecha_str).date()
        return d.month, d.year
    except Exception:
        return None, None

def cargar_pagos():
    return leer_csv(PAGOS_CSV)

def guardar_pagos(filas):
    escribir_csv(PAGOS_CSV, filas, PAGOS_FIELDS)

def pago_duplicado(miembro_id, mes, anio):
    pagos = cargar_pagos()
    for p in pagos:
        if p.get("miembro_id") == miembro_id and p.get("mes_pagado") == str(mes) and p.get("año") == str(anio):
            return True
    return False

def registrar_pago(miembro_id, nombre, monto, metodo, fecha_pago=None):
    miembro = buscar_miembro_por_id(miembro_id)
    if not miembro:
        raise ValueError("Miembro no encontrado")
    pagos = cargar_pagos()
    if fecha_pago is None:
        fecha_pago = hoy_str()
    mes, anio = mes_y_anio_de_fecha(fecha_pago)
    if mes is None:
        raise ValueError("Fecha de pago inválida")
    if pago_duplicado(miembro_id, mes, anio):
        raise ValueError(f"Pago duplicado para miembro {miembro_id} mes {mes} año {anio}")
    pago_id = generar_id(pagos, "pago_id")
    nuevo = {
        "pago_id": pago_id,
        "miembro_id": miembro_id,
        "nombre": nombre,
        "monto": f"{float(monto):.2f}",
        "fecha_pago": fecha_pago,
        "mes_pagado": str(mes),
        "año": str(anio),
        "metodo": metodo
    }
    pagos.append(nuevo)
    guardar_pagos(pagos)

    renovado = renovar_plan(miembro_id)
    return {"pago": nuevo, "renovado": renovado}
