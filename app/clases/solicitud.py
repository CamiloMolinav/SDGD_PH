from datetime import datetime
 
from clases.excepciones import ErrorSDGD
 
# Clase Solicitud
class Solicitud:
    """Un trámite que una persona le envía a otra."""

    # Atributos:
    # tipo: str
    # remitente: str
    # destinatario: str
    # fecha: datetime
    # estado: str

    def __init__(self, tipo, remitente, destinatario,
                 fecha=None, estado="Pendiente"):
        self.tipo = tipo
        self.remitente = remitente
        self.destinatario = destinatario
        self.fecha = fecha or datetime.now()
        self.estado = estado
    # Definimos el metodo aprobar para poder aprobar una solicitud.
    def aprobar(self):
        self._responder("Aprobada")

    # Definimos el metodo rechazar para poder rechazar una solicitud.
    def rechazar(self):
        self._responder("Rechazada")
        
    # Definimos el metodo _responder para poder cambiar el estado de la solicitud.
    def _responder(self, respuesta):
        if self.estado != "Pendiente":
            raise ErrorSDGD("Esa solicitud ya fue respondida.")
        self.estado = respuesta
