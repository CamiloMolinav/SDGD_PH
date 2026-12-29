import os
import sys
from datos.almacenamiento import AlmacenamientoJSON
from datos.conjunto import Conjunto
from ventanas.inicio_sesion import VentanaInicio



# Creamos el conjunto y lo cargamos desde el archivo JSON.
programa = sys.executable if hasattr(sys, "frozen") else __file__
carpeta = os.path.dirname(os.path.abspath(programa)) 
ruta = os.path.join(carpeta, "datos", "datos.json")

# Creamos el conjunto y lo cargamos desde el archivo JSON.
conjunto = Conjunto(AlmacenamientoJSON(ruta))
VentanaInicio(conjunto).mainloop()
