"""USO_DE_EXCEPCIONES (Unidad 6): Tomar 3 programas anteriores, refactorizarlos agregando
try-except (guardar como PROG_NN_V3) y comparar diferencias con una IA.
CONSEJO: Elige ejercicios muy cortos (como PROG_10, PROG_23 o PROG_29) para resolverlo en
menos de 15 minutos."""

def es_palindromo_v3(palabra):
    try:
        if not isinstance(palabra, str):
            raise ValueError("Debe ingresar una cadena de texto.")
        if palabra == palabra[::-1]:
            print("Es un palíndromo")
        else:
            print("No es un palíndromo")
    except ValueError as e:
        print("Error:", e)

def separar_pares_impares_v3(numeros):
    try:
        pila_pares = []
        pila_impares = []
        while len(numeros) > 0:
            numero = numeros.pop()
            if numero % 2 == 0:
                pila_pares.append(numero)
            else:
                pila_impares.append(numero)
        print("Pares:", pila_pares)
        print("Impares:", pila_impares)
    except (TypeError, AttributeError) as e:
        print("Error:", e)

def suma_lista_v3(lista):
    try:
        if not lista:
            return 0
        return lista[0] + suma_lista_v3(lista[1:])
    except (TypeError, IndexError) as e:
        print("Error:", e)
        return 0

palabra = input("Ingrese una palabra para verificar palíndromo: ")
es_palindromo_v3(palabra)

lista_numeros = [int(x) for x in input("Ingrese números separados por espacio: ").split()]
separar_pares_impares_v3(lista_numeros)

numeros_suma = [int(x) for x in input("Ingrese números para sumar separados por espacio: ").split()]
print("Suma total:", suma_lista_v3(numeros_suma))
