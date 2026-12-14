"""PROG_46 (Unidad 8 - Nivel 1): Función recursiva potencia(base, exponente) sin usar
** ni math.pow().
PISTA: Caso base: if exponente == 0: return 1. Paso recursivo: return base *
potencia(base, exponente - 1)."""

def potencia(base, exponente):
    if exponente == 0:
        return 1
    return base * potencia(base, exponente - 1)

base = int(input("Ingrese la base: "))
exponente = int(input("Ingrese el exponente: "))
print(base, "elevado a", exponente, "=", potencia(base, exponente))
