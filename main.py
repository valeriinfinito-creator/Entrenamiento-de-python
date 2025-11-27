# main.py
from usuarios import validar_usuario
import miembros, asistencias, entrenamientos, pagos, reportes

def menu_principal(usuario_record):
    rol = usuario_record.get("rol","")
    while True:
        print("VITALGYM")
        print(f"Usuario: {usuario_record.get('usuario')}  Rol: {rol}")
        print("1. Gestionar miembros")
        print("2. Registrar asistencia")
        print("3. Registrar entrenamiento")
        print("4. Registrar pago")
        print("5. Generar reporte mensual (CSV)")
        print("0. Salir")
        opt = input("Opción: ").strip()
        if opt == "1":
            menu_miembros()
        elif opt == "2":
            menu_asistencias()
        elif opt == "3":
            menu_entrenamientos()
        elif opt == "4":
            menu_pagos()
        elif opt == "5":
            menu_reportes()
        elif opt == "0":
            print("Saliendo")
            break
        else:
            print("Opción no válida")

def menu_miembros():
    while True:
        print("Miembros")
        print("1. Registrar miembro")
        print("2. Listar todos")
        print("3. Listar ACTIVOS")
        print("4. Buscar por ID")
        print("5. Renovar plan (manual)")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            nombre = input("Nombre: ")
            documento = input("Documento: ")
            telefono = input("Telefono: ")
            correo = input("Correo: ")
            plan = input("Plan (BÁSICO|PREMIUM|FULL): ").upper()
            nuevo = miembros.registrar_miembro(nombre, documento, telefono, correo, plan)
            print("Miembro registrado:", nuevo)
        elif opt == "2":
            filas = miembros.listar_miembros()
            for f in filas:
                print(f)
        elif opt == "3":
            filas = miembros.listar_miembros("ACTIVO")
            for f in filas:
                print(f)
        elif opt == "4":
            mid = input("miembro_id: ")
            f = miembros.buscar_miembro_por_id(mid)
            print(f or "No encontrado")
        elif opt == "5":
            mid = input("miembro_id: ")
            ok = miembros.renovar_plan(mid)
            print("Plan renovado +30 días." if ok else "Error: miembro no encontrado")
        elif opt == "0":
            break
        else:
            print("Opción inválida")

def menu_asistencias():
    while True:
        print("Asistencias")
        print("1. Registrar ENTRADA")
        print("2. Registrar SALIDA")
        print("3. Historial por miembro")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1" or opt == "2":
            tipo = "ENTRADA" if opt == "1" else "SALIDA"
            mid = input("miembro_id: ")
            try:
                reg = asistencias.registrar_asistencia(mid, tipo)
                print("Registro creado:", reg)
            except Exception as e:
                print("Error:", e)
        elif opt == "3":
            mid = input("miembro_id: ")
            hist = asistencias.historial_por_miembro(mid)
            for h in hist:
                print(h)
        elif opt == "0":
            break
        else:
            print("Opción inválida")

def menu_entrenamientos():
    while True:
        print("Entrenamientos")
        print("1. Registrar entrenamiento")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            mid = input("miembro_id: ")
            try:
                dur = int(input("Duración (min): "))
            except:
                print("Duración inválida")
                continue
            tipo = input("Tipo (CARDIO|FUERZA|HIIT|ESTIRAMIENTO): ").upper()
            try:
                reg = entrenamientos.registrar_entrenamiento(mid, dur, tipo)
                print("Entrenamiento registrado:", reg)
            except Exception as e:
                print("Error:", e)
        elif opt == "0":
            break
        else:
            print("Opción inválida")

def menu_pagos():
    while True:
        print("Pagos")
        print("1. Registrar pago")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            mid = input("miembro_id: ")
            miembro = miembros.buscar_miembro_por_id(mid)
            if not miembro:
                print("Miembro no encontrado")
                continue
            nombre = miembro.get("nombre","")
            try:
                monto = float(input("Monto: "))
            except:
                print("Monto inválido")
                continue
            metodo = input("Metodo (EFECTIVO|TARJETA|TRANSFERENCIA): ").upper()
            try:
                res = pagos.registrar_pago(mid, nombre, monto, metodo)
                print("Pago registrado:", res["pago"])
                print("Renovación:", "OK" if res["renovado"] else "FALLIDA")
            except Exception as e:
                print("Error:", e)
        elif opt == "0":
            break
        else:
            print("Opción inválida")

def menu_reportes():
    print("Generar reporte mensual")
    try:
        mes = int(input("Mes (1-12): "))
        anio = int(input("Año (YYYY): "))
    except:
        print("Mes/año inválidos")
        return
    ruta = f"reporte_{anio}_{mes:02d}.csv"
    salida = reportes.generar_reporte(mes, anio, ruta)
    print("Reporte generado en", salida)

def main():
    print("Bienvenido a VitalGym")
    # actualizar estados por fecha
    miembros.actualizar_estados_por_fecha()
    usuario = input("Usuario: ").strip()
    contrasena = input("Contraseña: ").strip()
    user = validar_usuario(usuario, contrasena)
    if not user:
        print("Credenciales incorrectas. Saliendo")
        return
    menu_principal(user)

if __name__ == "__main__":
    main()
