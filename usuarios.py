# usuarios.py
import csv
import os

USUARIOS_CSV = "usuarios.csv"
USUARIOS_FIELDS = ["usuario", "contrasena", "rol"]
ENCODING = "utf-8"

def leer_csv(ruta):
    if not os.path.exists(ruta):
        return []
    with open(ruta, newline="", encoding=ENCODING) as f:
        return list(csv.DictReader(f))

def validar_usuario(usuario: str, contrasena: str):
    #Devuelve el registro (dict) del usuario si credenciales correctas, sino None
    
    filas = leer_csv(USUARIOS_CSV)
    for f in filas:
        if f.get("usuario") == usuario and f.get("contrasena") == contrasena:
            return f
    return None

