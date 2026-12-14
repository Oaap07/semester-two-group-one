"""
PROG_35: En las recientes elecciones compitieron 5 candidatos: BELGRANO,
PUEYRREDON, URQUIZA, ROSAS y SAAVEDRA. Se dispone del archivo votos.txt,
donde cada línea representa un voto emitido con el nombre del candidato
correspondiente.
Objetivo: Escribir un programa que lea el archivo, contabilice los votos
obtenidos por cada candidato, calcule el porcentaje correspondiente e
informe quién resultó ganador de la elección.
Consigna paso a paso:
1. Leer el archivo votos.txt línea por línea.
2. Contabilizar los votos de cada uno de los 5 candidatos.
3. Calcular el total de votos procesados y el porcentaje
correspondiente a cada candidato sobre el total.
4. Determinar cuál de los candidatos obtuvo la mayor cantidad de
votos.
5. Imprimir en pantalla el informe con el detalle de votos por
candidato, sus porcentajes y el candidato ganador.
"""

def procesar_elecciones():
    conteo_votos = {
        "BELGRANO": 0,
        "PUEYRREDON": 0,
        "URQUIZA": 0,
        "ROSAS": 0,
        "SAAVEDRA": 0
    }

    # TODO 1: Abrir el archivo 'votos.txt' en modo lectura y leerlo línea por línea.
    # Por cada línea, obtener el nombre del candidato (recordar usar .strip())
    # y acumular el voto en el diccionario 'conteo_votos'.
    with open("votos.txt", "r", encoding="utf-8") as archivo:
        for linea in archivo:
            candidato = linea.strip().upper()
            if candidato in conteo_votos:
                conteo_votos[candidato] += 1

    # TODO 2: Calcular el total de votos emitidos sumando los valores del diccionario.
    # Validación: Si no hay votos, cortamos la ejecución
    total_votos = sum(conteo_votos.values())
    if total_votos == 0:
        print("El archivo está vacío o no contiene votos válidos.")
        return

    # Determinamos el ganador usando la función max y una función lambda
    ganador = max(conteo_votos, key=lambda candidato: conteo_votos[candidato])
    votos_ganador = conteo_votos[ganador]

    # TODO 3: Imprimir los resultados.
    # - Mostrar el total de votos emitidos.
    # - Recorrer el diccionario e imprimir cada candidato con su cantidad de votos y su porcentaje sobre el total.
    # - Mostrar el nombre del ganador e informar su cantidad de votos y el porcentaje obtenido.
    print(f"Total de votos emitidos: {total_votos}\n")

    for candidato, votos in conteo_votos.items():
        porcentaje = (votos / total_votos) * 100
        print(f"{candidato}: {votos} votos ({porcentaje:.2f}%)")

    porcentaje_ganador = (votos_ganador / total_votos) * 100
    print(f"\nGanador: {ganador} con {votos_ganador} votos ({porcentaje_ganador:.2f}%)")


# Llamada a la función
procesar_elecciones()

