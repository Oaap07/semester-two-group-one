import json
import os
import tambo_json


def cargar_datos(ruta_archivo: str) -> dict:
    """Carga el diccionario desde el archivo JSON. Si no existe o está corrupto, retorna un dict vacío."""
    if not os.path.exists(ruta_archivo):
        return {}
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
            return datos if isinstance(datos, dict) else {}
    except (json.JSONDecodeError, OSError) as e:
        print(f"[Error] No se pudo leer '{ruta_archivo}': {e}")
        return {}


def guardar_datos(ruta_archivo: str, datos: dict) -> None:
    """Guarda el diccionario en el archivo JSON con formato legible."""
    try:
        with open(ruta_archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
    except OSError as e:
        print(f"[Error] No se pudo guardar '{ruta_archivo}': {e}")


def ver_ordenes(ruta_archivo: str) -> None:
    """Muestra todos los registros de ordeñe almacenados en el JSON."""
    datos = cargar_datos(ruta_archivo)
    print("\n--- REGISTROS DE ORDEÑE ---")
    if not datos:
        print("No hay registros cargados.")
        return

    for clave, info in datos.items():
        litros = info.get("litros", "N/A")
        temp = info.get("temperatura_tanque", "N/A")
        turno = info.get("turno", "N/A")
        print(f"{clave} | Litros: {litros} L | Temp. Tanque: {temp} °C | Turno: {turno}")


def agregar_vaca(ruta_archivo: str) -> None:
    """Agrega un nuevo registro validando ID único, tipos float y turno."""
    datos = cargar_datos(ruta_archivo)

    clave = input("Ingrese el ID único de la vaca (ej. VACA_011): ").strip().upper()
    if not clave:
        print("[Error] El ID no puede estar vacío.")
        return

    if clave in datos:
        print(f"[Error] El ID '{clave}' ya existe en el registro.")
        return

    try:
        litros = float(input("Ingrese los litros producidos: ").strip().replace(",", "."))
        temperatura = float(input("Ingrese la temperatura del tanque (°C): ").strip().replace(",", "."))

        turno_input = input("Ingrese el turno (Mañana / Tarde): ").strip().lower()
        # Acepta "mañana" o "manana" para evitar problemas con la tilde en consola
        if turno_input in ("mañana", "manana"):
            turno = "Mañana"
        elif turno_input == "tarde":
            turno = "Tarde"
        else:
            raise ValueError("El turno debe ser 'Mañana' o 'Tarde'.")

    except ValueError as e:
        print(f"[Error de entrada] Datos inválidos: {e}")
        return

    datos[clave] = {
        "litros": round(litros, 2),
        "temperatura_tanque": round(temperatura, 2),
        "turno": turno,
    }
    guardar_datos(ruta_archivo, datos)
    print(f"[OK] Registro '{clave}' agregado correctamente.")


def editar_temperatura(ruta_archivo: str) -> None:
    """Actualiza la temperatura del tanque para un ID existente."""
    datos = cargar_datos(ruta_archivo)

    clave = input("Ingrese el ID de la vaca a editar (ej. VACA_001): ").strip().upper()
    if clave not in datos:
        print(f"[Error] No se encontró el registro '{clave}'.")
        return

    try:
        nueva_temp = float(input("Ingrese la nueva temperatura del tanque (°C): ").strip().replace(",", "."))
    except ValueError:
        print("[Error de entrada] La temperatura debe ser un número válido (float).")
        return

    datos[clave]["temperatura_tanque"] = round(nueva_temp, 2)
    guardar_datos(ruta_archivo, datos)
    print(f"[OK] Temperatura de '{clave}' actualizada a {datos[clave]['temperatura_tanque']} °C.")


def eliminar_vaca(ruta_archivo: str) -> None:
    """Elimina un registro de vaca tras validar que su ID exista."""
    datos = cargar_datos(ruta_archivo)

    clave = input("Ingrese el ID de la vaca a eliminar (ej. VACA_001): ").strip().upper()
    if clave not in datos:
        print(f"[Error] No se encontró el registro '{clave}'. No se eliminó nada.")
        return

    del datos[clave]
    guardar_datos(ruta_archivo, datos)
    print(f"[OK] Registro '{clave}' eliminado correctamente.")


def main() -> None:
    ARCHIVO = "ordene.json"
    tambo_json.simular_ordene_json(ARCHIVO, 10)

    opcion = ""
    while opcion != "5":
        print("\n=== CRUD MONITOREO DE TAMBO (JSON) ===")
        print("1. Ver lista de ordeñe")
        print("2. Registrar nueva vaca/ordeñe")
        print("3. Actualizar temperatura de tanque")
        print("4. Eliminar registro de vaca")
        print("5. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            ver_ordenes(ARCHIVO)
        elif opcion == "2":
            agregar_vaca(ARCHIVO)
        elif opcion == "3":
            editar_temperatura(ARCHIVO)
        elif opcion == "4":
            eliminar_vaca(ARCHIVO)
        elif opcion == "5":
            print("Saliendo...")
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()