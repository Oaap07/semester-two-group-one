"""PROG_49 (Unidad 8 - Nivel 3): Función recursiva contar_caracter(texto, c).
PISTA: Caso base: if not texto: return 0. Paso recursivo: suma = 1 if texto[0] == c
else 0 y retornas suma + contar_caracter(texto[1:], c)."""

def contar_caracter(texto, c):
    if not texto:
        return 0
    suma = 1 if texto[0] == c else 0
    return suma + contar_caracter(texto[1:], c)

texto = input("Ingrese un texto: ")
caracter = input("Ingrese el caracter a contar: ")
print("El caracter", caracter, "aparece", contar_caracter(texto, caracter), "veces.")
