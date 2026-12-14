import json
import random
def simular_ordene_json(ruta_archivo: str = "ordene.json", cantidad_vacas: int = 10) -> None:
    ordene_dict = {}
    mitad = cantidad_vacas // 2
    for v in range(1,cantidad_vacas + 1):
        clave = f"VACA_v:02d"
        ordene_dict[clave] = {
        "litros": round(random.uniform(8.0,25.0),2),
        "temperatura_tanque": round(random.uniform(3.0,6.5),2),
        "turno": "Mañana" if v <= mitad else "Tarde"
    }
    with open(ruta_archivo, "w", encoding="utf-8") as f:
        json.dump(ordene_dict, f, indent=4)
    print(f"[tambo_json.py] Archivo '{ruta_archivo}' generado con exito.")