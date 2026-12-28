import json
from pathlib import Path
from app.clases.excepciones import DatosDanadosError

RUTA_DATOS = Path(__file__).resolve().parent / "datos_sdgd.json"

def cargar_datos(ruta: Path = RUTA_DATOS) -> dict:
    try:
        with ruta.open("r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        raise DatosDanadosError("El archivo de datos está dañado.") from exc

def guardar_datos(data: dict, ruta: Path = RUTA_DATOS) -> None:
    tmp = ruta.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    tmp.replace(ruta)
