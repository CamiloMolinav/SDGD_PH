from datetime import datetime
 
from clases.excepciones import ErrorSDGD
 
 
class Solicitud:
    """Un trámite que una persona le envía a otra."""
 
    def __init__(self, tipo, remitente, destinatario,
                 fecha=None, estado="Pendiente"):
        self.tipo = tipo
        self.remitente = remitente
        self.destinatario = destinatario
        self.fecha = fecha or datetime.now()
        self.estado = estado
 
    def aprobar(self):
        self._responder("Aprobada")
 
    def rechazar(self):
        self._responder("Rechazada")
 
    def _responder(self, respuesta):
        if self.estado != "Pendiente":
            raise ErrorSDGD("Esa solicitud ya fue respondida.")
        self.estado = respuesta
