import csv
from pathlib import Path
import tambo


def _obtener_ruta_csv(ruta_archivo: str) -> Path:
    """Resuelve la ruta del CSV relativa a main.py o al directorio actual."""
    ruta = Path(ruta_archivo)
    if ruta.is_absolute() or ruta.exists():
        return ruta
    return Path(__file__).resolve().parent / ruta_archivo


def _leer_registros(ruta_archivo: str) -> list[dict]:
    """Lee ordene.csv y devuelve una lista de registros tipados."""
    ruta = _obtener_ruta_csv(ruta_archivo)
    registros = []
    with open(ruta, "r", encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            registros.append({
                "vaca_id": int(fila["vaca_id"]),
                "litros": float(fila["litros"]),
                "temperatura_tanque": float(fila["temperatura_tanque"]),
                "turno": fila["turno"].strip(),
            })
    return registros


def litros_totales_por_turno(ruta_archivo: str) -> None:
    # TODO 1: Leer 'ordene.csv' e informar el total de litros en 'Mañana' y 'Tarde'.
    try:
        registros = _leer_registros(ruta_archivo)
    except FileNotFoundError:
        print(f"No se encontró el archivo '{ruta_archivo}'.")
        return

    totales = {"Mañana": 0.0, "Tarde": 0.0}
    for r in registros:
        if r["turno"] in totales:
            totales[r["turno"]] += r["litros"]

    print("\n--- LITROS TOTALES POR TURNO ---")
    print(f"Mañana: {totales['Mañana']:.2f} L")
    print(f"Tarde:  {totales['Tarde']:.2f} L")
    print(f"Total general: {totales['Mañana'] + totales['Tarde']:.2f} L")


def reportar_alertas_temperatura(ruta_archivo: str, limite_temp: float = 4.5) -> None:
    # TODO 2: Recorrer el archivo y mostrar los registros que superen el limite_temp.
    try:
        registros = _leer_registros(ruta_archivo)
    except FileNotFoundError:
        print(f"No se encontró el archivo '{ruta_archivo}'.")
        return

    alertas = [r for r in registros if r["temperatura_tanque"] > limite_temp]

    print(f"\n--- ALERTAS DE CADENA DE FRÍO (> {limite_temp:.1f} °C) ---")
    if not alertas:
        print("No se registraron temperaturas por encima del límite.")
        return

    for r in alertas:
        print(
            f"Vaca #{r['vaca_id']:>3} | Turno: {r['turno']:<6} | "
            f"Temp: {r['temperatura_tanque']:.2f} °C | Litros: {r['litros']:.2f} L"
        )
    print(f"Total de alertas: {len(alertas)}")


def informe_calidad_y_promedios(ruta_archivo: str, limite_temp: float = 4.5) -> None:
    # TODO 3: Calcular por turno (Mañana y Tarde):
    # - Porcentaje de litros aptos (temperatura <= limite_temp) sobre el total del turno.
    # - Promedio de litros producidos por vaca en cada turno.
    try:
        registros = _leer_registros(ruta_archivo)
    except FileNotFoundError:
        print(f"No se encontró el archivo '{ruta_archivo}'.")
        return

    print(f"\n--- CALIDAD Y PROMEDIOS POR TURNO (Límite ≤ {limite_temp:.1f} °C) ---")
    for turno in ("Mañana", "Tarde"):
        subset = [r for r in registros if r["turno"] == turno]
        cant_vacas = len(subset)
        total_litros = sum(r["litros"] for r in subset)
        litros_aptos = sum(
            r["litros"] for r in subset if r["temperatura_tanque"] <= limite_temp
        )

        promedio_vaca = (total_litros / cant_vacas) if cant_vacas > 0 else 0.0
        pct_aptos = (litros_aptos / total_litros * 100) if total_litros > 0 else 0.0

        print(f"\nTurno {turno} ({cant_vacas} vacas):")
        print(f"  - Promedio por vaca: {promedio_vaca:.2f} L")
        print(f"  - Litros aptos: {litros_aptos:.2f} L / {total_litros:.2f} L ({pct_aptos:.2f}%)")


def main() -> None:
    ARCHIVO = "ordene.csv"
    tambo.simular_ordene_csv(ARCHIVO, 100)
    opcion = ""
    while opcion != "4":
        print("\n=== SISTEMA DE MONITOREO DE TAMBO ===")
        print("1. Litros totales acumulados por turno")
        print("2. Reporte de alertas de temperatura (> 4.5°C)")
        print("3. Informe de calidad (%) y promedio de litros por vaca")
        print("4. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            litros_totales_por_turno(ARCHIVO)
        elif opcion == "2":
            reportar_alertas_temperatura(ARCHIVO)
        elif opcion == "3":
            informe_calidad_y_promedios(ARCHIVO)
        elif opcion == "4":
            print("Saliendo del programa...")
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()