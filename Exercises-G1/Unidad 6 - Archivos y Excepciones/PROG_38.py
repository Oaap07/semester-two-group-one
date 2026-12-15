"""PROG_38 (Unidad 6): Leer cosecha.csv para buscar por fecha, armar matriz {id_arbol:
{mes: peso}} y hallar las manzanas más pesadas.
PISTA: Al leer el CSV, usa next(archivo) antes del bucle for para saltarte la fila de encabezados
sin usar contadores extra. Usa .strip().split(",") para separar las columnas."""

matriz = {}

with open("cosecha.csv", "r", encoding="utf-8") as archivo:
    next(archivo)
    for linea in archivo:
        datos = linea.strip().split(",")
        id_arbol = int(datos[0])
        mes = int(datos[1])
        peso = int(datos[2])
        if id_arbol not in matriz:
            matriz[id_arbol] = {}
        matriz[id_arbol][mes] = peso

print("Matriz {id_arbol: {mes: peso}}:")
for arbol in sorted(matriz.keys()):
    print(arbol, ":", matriz[arbol])

mas_pesadas = []
max_peso = 0
for arbol in matriz:
    for mes in matriz[arbol]:
        if matriz[arbol][mes] > max_peso:
            max_peso = matriz[arbol][mes]
            mas_pesadas = [(arbol, mes)]
        elif matriz[arbol][mes] == max_peso:
            mas_pesadas.append((arbol, mes))

print("\nManzana(s) más pesada(s) de", max_peso, "gramos:")
for arbol, mes in mas_pesadas:
    print("Árbol", arbol, "- Mes", mes)
