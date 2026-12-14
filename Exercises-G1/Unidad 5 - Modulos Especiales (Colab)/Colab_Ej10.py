"""Unidad 5 - Colab (Ej. 10 - NumPy): Crear matriz 2×2, calcular determinante,
autovalores, inversa y verificar la identidad (A · A⁻¹).
PISTA: Usa np.round(A @ np.linalg.inv(A)) al final para evitar ver decimales ínfimos como
0.0000000000000002 en la diagonal secundaria."""

import numpy as np

A = np.array([[4, 7],
              [2, 6]])

det = np.linalg.det(A)
autovalores = np.linalg.eigvals(A)
inversa = np.linalg.inv(A)
identidad = np.round(A @ inversa)

print("Matriz A:")
print(A)
print("\nDeterminante:", det)
print("\nAutovalores:", autovalores)
print("\nInversa de A:")
print(inversa)
print("\nA · A⁻¹ (identidad):")
print(identidad)
