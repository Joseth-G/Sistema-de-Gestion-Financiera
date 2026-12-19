import os
from pathlib import Path

def obtenerBdPath (nombre="fms.db"):
    baseDatos = os.getenv("FLET_APP_STORAGE_DATA")

    if baseDatos:
        carpeta = Path(baseDatos)
    else:
        appdata = os.getenv("APPDATA")
        carpeta = Path(appdata) / "FMS" if appdata else Path.home() / ".fms"

    carpeta.mkdir(parents=True, exist_ok=True)

    return carpeta / nombre
