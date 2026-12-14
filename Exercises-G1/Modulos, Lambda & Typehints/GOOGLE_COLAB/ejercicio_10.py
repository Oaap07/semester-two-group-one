import numpy as np
# --- EJERCICIO 10: NUMPY ---
print("--- NumPy: Matriz 2x2 ---")
A = np.array([[4, 7], [2, 6]])
print(A)
# TODO: Calcular Det, Inv y multiplicar

det = np.linalg.det(A)
inv = np.linalg.inv(A)
identidad = np.round(A @ inv)

