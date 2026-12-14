"""PROG_36 (Unidad 6 - Robot 10×10): Leer movimientos_robot.txt, mover un robot en
una matriz y lanzar raise IndexError si choca con los bordes.
PISTA CLAVE: Guarda f_nueva, c_nueva = f_actual, c_actual antes de los if/elif de
dirección. Si el movimiento es válido (no saltó el IndexError), recién ahí limpias matriz[f_actual]
[c_actual] = '_', actualizas f_actual, c_actual y marcas [R]. Crea un
movimientos_robot.txt de prueba con 6 o 7 órdenes (incluyendo un choque contra el borde
superior) para testearlo."""

matriz = [["_" for _ in range(10)] for _ in range(10)]
f_actual, c_actual = 0, 0
matriz[f_actual][c_actual] = "R"

with open("movimientos_robot.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        direccion = linea.strip().upper()
        f_nueva, c_nueva = f_actual, c_actual
        if direccion == "ARRIBA":
            f_nueva -= 1
        elif direccion == "ABAJO":
            f_nueva += 1
        elif direccion == "IZQUIERDA":
            c_nueva -= 1
        elif direccion == "DERECHA":
            c_nueva += 1
        else:
            print("Dirección desconocida:", direccion)
            continue
        if f_nueva < 0 or f_nueva >= 10 or c_nueva < 0 or c_nueva >= 10:
            raise IndexError("El robot chocó contra el borde en la dirección " + direccion)
        matriz[f_actual][c_actual] = "_"
        f_actual, c_actual = f_nueva, c_nueva
        matriz[f_actual][c_actual] = "R"

for fila in matriz:
    print(" ".join(fila))
print("\nPosición final del robot: Fila", f_actual, "Columna", c_actual)
