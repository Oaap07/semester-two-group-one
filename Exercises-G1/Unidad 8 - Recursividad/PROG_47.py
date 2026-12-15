"""PROG_47 (Unidad 8 - Nivel 2): Función recursiva suma_lista(lista).
PISTA: if not lista: return 0 y en el caso recursivo return lista[0] +
suma_lista(lista[1:])."""

def suma_lista(lista):
    if not lista:
        return 0
    return lista[0] + suma_lista(lista[1:])

numeros = [int(x) for x in input("Ingrese números separados por espacio: ").split()]
print("Suma total:", suma_lista(numeros))
