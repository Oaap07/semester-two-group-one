"""
PROG_45: Factorial de n
Consigna: Escribir una función factorial(n) que calcule el factorial de
un número entero positivo n (n! = n × (n − 1) × ... × 1).
Pista: Mantené presente la definición matemática: 0! = 1 y 1! = 1 (tus
casos base). Para el paso recursivo, recordá que n! = n × (n − 1)!.
Casos de prueba:
def factorial(n):
...
print(factorial(5)) # -> 120
print(factorial(1)) # -> 1
"""

n = int(input('Ingrese un numero: '))

while n < 0:
    n = int(input('Ingrese un numero: '))
else:
    resultado = 1
    for i in range(1,n+1,1):
        resultado = resultado * i
        print(resultado)
