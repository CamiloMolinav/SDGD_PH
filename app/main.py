import os
 
from datos.almacenamiento import AlmacenamientoJSON
from datos.conjunto import Conjunto
from ventanas.inicio_sesion import VentanaInicio
 
carpeta = os.path.dirname(os.path.abspath(__file__))
ruta = os.path.join(carpeta, "datos", "datos.json")
 
conjunto = Conjunto(AlmacenamientoJSON(ruta))
VentanaInicio(conjunto).mainloop()
