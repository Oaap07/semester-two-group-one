"""
PROG_48: Invertir una cadena de texto
Consigna: Escribir una función invertir_cadena(texto) que reciba un
string y devuelva la cadena invertida.
Pista: Al igual que con las listas, podés cortar strings con slicing.
Si el string tiene 0 o 1 carácter, ya está invertido (caso base). Para
invertirlo recursivamente, tomá el último carácter (texto[-1]) y
concatenale la inversión del resto de la cadena (texto[:-1]).
Casos de prueba:
def invertir_cadena (cadena):
...
print(invertir_cadena("hola")) # -> "aloh"
print(invertir_cadena("a")) # -> "a"
"""

palabra = input('Ingrese una palabra: ')
palabra_invertida = palabra[::-1]

print(palabra_invertida)
