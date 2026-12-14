"""PROG_40 (Unidad 6): Leer vivero.csv, agregar plantas en modo "a" (append) y filtrar por
urgencia de riego.
CUIDADO: Al abrir en modo "a", asegúrate de escribir el salto de línea \n al final de la cadena (f"
{id},{nombre}...\n") para que el próximo registro no quede pegado en la misma línea."""

agregar = input("¿Quiere agregar una planta? (s/n): ").strip().lower()
if agregar == "s":
    id_planta = input("ID: ")
    nombre = input("Nombre: ")
    dias_sin_regar = int(input("Días sin regar: "))
    frecuencia_riego = int(input("Frecuencia de riego (días): "))
    with open("vivero.csv", "a", encoding="utf-8") as archivo:
        archivo.write(f"{id_planta},{nombre},{dias_sin_regar},{frecuencia_riego}\n")
    print("Planta agregada.")

print("\n--- PLANTAS CON URGENCIA DE RIEGO ---")
with open("vivero.csv", "r", encoding="utf-8") as archivo:
    next(archivo)
    for linea in archivo:
        datos = linea.strip().split(",")
        id_planta = datos[0]
        nombre = datos[1]
        dias_sin_regar = int(datos[2])
        frecuencia_riego = int(datos[3])
        if dias_sin_regar >= frecuencia_riego:
            print(id_planta, "-", nombre, "- Días sin regar:", dias_sin_regar,
                  "- Máximo:", frecuencia_riego)
