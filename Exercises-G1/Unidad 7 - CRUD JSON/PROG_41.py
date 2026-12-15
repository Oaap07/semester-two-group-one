"""PROG_41 (Unidad 7 - CRUD Manzanas JSON): Crear, leer, editar peso y eliminar registros
en cosecha.json.
ATAJO: Como ya hiciste el PROG_38, conoces la estructura de datos de las manzanas. Implementa
primero cargar_datos y guardar_datos con with open(...); las 4 opciones del menú son
variaciones de if clave in datos:."""

import json
import os

RUTA_ARCHIVO = "cosecha.json"

def cargar_datos():
    if not os.path.exists(RUTA_ARCHIVO):
        return {}
    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def guardar_datos(datos):
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

def crear_registro():
    datos = cargar_datos()
    clave = input("Ingrese la clave del registro (ej. REG_001): ")
    if clave in datos:
        print("Esa clave ya existe.")
        return
    id_arbol = int(input("ID del árbol: "))
    mes = int(input("Mes (1-12): "))
    dia = int(input("Día: "))
    peso = int(input("Peso en gramos: "))
    datos[clave] = {"id_arbol": id_arbol, "mes": mes, "dia": dia, "peso": peso}
    guardar_datos(datos)
    print("Registro creado.")

def leer_registros():
    datos = cargar_datos()
    if not datos:
        print("No hay registros.")
        return
    for clave, valor in datos.items():
        print(clave, ":", valor)

def editar_peso():
    datos = cargar_datos()
    clave = input("Ingrese la clave del registro a editar: ")
    if clave not in datos:
        print("La clave no existe.")
        return
    nuevo_peso = int(input("Nuevo peso en gramos: "))
    datos[clave]["peso"] = nuevo_peso
    guardar_datos(datos)
    print("Peso actualizado.")

def eliminar_registro():
    datos = cargar_datos()
    clave = input("Ingrese la clave del registro a eliminar: ")
    if clave not in datos:
        print("La clave no existe.")
        return
    del datos[clave]
    guardar_datos(datos)
    print("Registro eliminado.")

def menu():
    while True:
        print("\n--- CRUD MANZANAS ---")
        print("1. Crear registro")
        print("2. Leer registros")
        print("3. Editar peso")
        print("4. Eliminar registro")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            crear_registro()
        elif opcion == "2":
            leer_registros()
        elif opcion == "3":
            editar_peso()
        elif opcion == "4":
            eliminar_registro()
        elif opcion == "0":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

menu()
