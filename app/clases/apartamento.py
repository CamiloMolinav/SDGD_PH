from clases.estado_financiero import EstadoFinanciero
from clases.excepciones import ErrorSDGD
 
class Apartamento:
    """Reúne todo lo que pertenece a un inmueble."""
 
    def __init__(self, torre, numero):
        self.torre = torre
        self.numero = numero
        self.personas = {"propietario": None, "arrendatario": None}
        self.estado = EstadoFinanciero()
        self.parqueadero = None
        self.solicitudes = []
        self.paquetes = []
 
    def obtener_clave(self):
        return f"T{self.torre}-{self.numero}"

    def obtener_clave(self):
        return f"T{self.torre}-{self.numero}"
 
    def agregar_persona(self, rol, nombre):
        if self.personas[rol] is not None:
            raise ErrorSDGD(f"El apartamento ya tiene {rol}.")
        self.personas[rol] = nombre
 
    def eliminar_persona(self, rol):
        if self.personas[rol] is None:
            raise ErrorSDGD(f"El apartamento no tiene {rol}.")
        self.personas[rol] = None
 
    def tiene_propietario(self):
        return self.personas["propietario"] is not None
