from pathlib import Path
import random


def simular_ordene_csv(
    ruta_archivo: str = "ordene.csv", cantidad_vacas: int = 100
) -> None:
    """Genera la mitad de las vacas en turno Mañana y la otra mitad en turno Tarde."""
    ruta = Path(ruta_archivo)
    if not ruta.is_absolute():
        ruta = Path(__file__).resolve().parent / ruta

    try:
        with open(ruta, "w", encoding="utf-8", newline="") as f:
            f.write("vaca_id,litros,temperatura_tanque,turno\n")
            mitad = cantidad_vacas // 2
            for vaca_id in range(1, cantidad_vacas + 1):
                turno = "Mañana" if vaca_id <= mitad else "Tarde"
                litros = round(random.uniform(8.0, 25.0), 2)
                temp = round(random.uniform(3.0, 6.5), 2)
                f.write(f"{vaca_id},{litros},{temp},{turno}\n")
        print(f"[tambo.py] Registro de ordeñe generado en '{ruta}'.\n")
    except OSError as e:
        print(f"Error al generar archivo: {e}")