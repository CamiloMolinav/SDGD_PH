# Traemos la Excepcion
from clases.excepciones import ParqueaderoOcupadoError

class Parqueadero:
    """Un cupo de parqueadero del conjunto."""

# Definimos el metodo __init__ para poder inicializar el numero del parqueadero y su disponibilidad.
    def __init__(self, numero):
        self.numero = numero
        self.disponible = True

#Aqui traemos la Excepcion de ParqueaderoOcupadoError para poder usarla en el metodo asignar.
    def asignar(self, apartamento):
        if not self.disponible:
            raise ParqueaderoOcupadoError("Ese parqueadero ya está ocupado.")
        if apartamento.parqueadero is not None:
            apartamento.parqueadero.liberar()
        apartamento.parqueadero = self
        self.disponible = False
        
#Defibimos el metodo liberar para poder liberar el parqueadero cuando se retire el arrendatario.
    def liberar(self):
        self.disponible = True