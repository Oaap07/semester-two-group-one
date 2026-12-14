"""PROG_43 (Unidad 7 - CRUD Vivero JSON): Crear, leer, resetear riego (dias_sin_regar =
0) y eliminar plantas en vivero.json.
ATAJO: Usa ensure_ascii=False dentro de json.dump() para que los nombres con tilde o ñ se
guarden correctamente sin códigos extraños."""

import json
import os

RUTA_ARCHIVO = "vivero.json"

def cargar_datos():
    if not os.path.exists(RUTA_ARCHIVO):
        return {}
    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def guardar_datos(datos):
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

def crear_planta():
    datos = cargar_datos()
    id_planta = input("ID de la planta: ")
    if id_planta in datos:
        print("Esa ID ya existe.")
        return
    nombre = input("Nombre: ")
    dias_sin_regar = int(input("Días sin regar: "))
    frecuencia_riego = int(input("Frecuencia de riego (días): "))
    datos[id_planta] = {"nombre": nombre, "dias_sin_regar": dias_sin_regar,
                        "frecuencia_riego": frecuencia_riego}
    guardar_datos(datos)
    print("Planta creada.")

def leer_plantas():
    datos = cargar_datos()
    if not datos:
        print("No hay plantas.")
        return
    for id_planta, planta in datos.items():
        print(id_planta, ":", planta)

def resetear_riego():
    datos = cargar_datos()
    id_planta = input("ID de la planta a resetear riego: ")
    if id_planta not in datos:
        print("La ID no existe.")
        return
    datos[id_planta]["dias_sin_regar"] = 0
    guardar_datos(datos)
    print("Riego reseteado.")

def eliminar_planta():
    datos = cargar_datos()
    id_planta = input("ID de la planta a eliminar: ")
    if id_planta not in datos:
        print("La ID no existe.")
        return
    del datos[id_planta]
    guardar_datos(datos)
    print("Planta eliminada.")

def menu():
    while True:
        print("\n--- CRUD VIVERO ---")
        print("1. Crear planta")
        print("2. Leer plantas")
        print("3. Resetear riego")
        print("4. Eliminar planta")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            crear_planta()
        elif opcion == "2":
            leer_plantas()
        elif opcion == "3":
            resetear_riego()
        elif opcion == "4":
            eliminar_planta()
        elif opcion == "0":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

menu()
