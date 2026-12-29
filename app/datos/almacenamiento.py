import json
import os
from typing import Protocol
 
from clases.excepciones import DatosDanadosError
 
 
class Almacenamiento(Protocol):
    def cargar(self): ...
    def guardar(self, datos): ...
 
 
class AlmacenamientoJSON:
    """Lee y guarda los datos en un archivo .json."""
 
    def __init__(self, ruta):
        self.ruta = ruta
 
    def cargar(self):
        try:
            with open(self.ruta,
                      encoding="utf-8") as datos:
                return json.load(datos)
        except FileNotFoundError:
            return {}
        except json.JSONDecodeError as error:
            raise DatosDanadosError(
                "El archivo de datos está dañado."
            ) from error
            
    def guardar(self, datos):
        copia = self.ruta + ".tmp"
        with open(copia, "w",
                  encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=2,
                      ensure_ascii=False)
        os.replace(copia, self.ruta)
