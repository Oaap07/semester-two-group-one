"""PROG_44 (Unidad 8 - Nivel 1): Función recursiva cuenta_regresiva(n).
PISTA: Tu caso base es if n == 0: print("¡Despegue!") seguido de return. Si no, imprime
n y llama a cuenta_regresiva(n - 1)."""

def cuenta_regresiva(n):
    if n == 0:
        print("¡Despegue!")
        return
    print(n)
    cuenta_regresiva(n - 1)

numero = int(input("Ingrese un número para la cuenta regresiva: "))
cuenta_regresiva(numero)
