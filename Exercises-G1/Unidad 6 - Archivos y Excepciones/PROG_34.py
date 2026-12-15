"""PROG_34 (Unidad 6): Leer llegaron.txt y salieron.txt para generar
abandonaron.txt.
CONSEJO DE VELOCIDAD: Convierte la lista llegaron a un conjunto (llegaron = set(...)) antes
de comparar; la búsqueda será instantánea y más limpia."""

with open("llegaron.txt", "r", encoding="utf-8") as archivo:
    llegaron = set(linea.strip() for linea in archivo if linea.strip())

with open("salieron.txt", "r", encoding="utf-8") as archivo:
    salieron = set(linea.strip() for linea in archivo if linea.strip())

abandonaron = llegaron - salieron

with open("abandonaron.txt", "w", encoding="utf-8") as archivo:
    for persona in sorted(abandonaron):
        archivo.write(persona + "\n")

print("Se generó el archivo abandonaron.txt con", len(abandonaron), "persona(s).")
