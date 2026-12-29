from datetime import datetime, timedelta

# clase paquete
class Paquete:
    """Un paquete que llegó a la portería."""
    
    PLAZO = timedelta(hours = 72 )
# Definimos el metodo __init__ para poder inicializar la descripcion, fecha de llegada y si fue entregado o no.
    def __init__(self, descripcion, fecha_llegada=None, entregado=False):
        self.descripcion = descripcion
        self.fecha_llegada = fecha_llegada or datetime.now()
        self.entregado = entregado
# Definimos el metodo entregar para poder marcar el paquete como entregado.   
    def entregar(self):
        self.entregado = True
# Definimos el metodo esta_vencido para poder verificar si el paquete esta vencido o no.    
    def esta_vencido(self):
        tiempo = datetime.now() - self.fecha_llegada
        return not self.entregado and tiempo > self.PLAZO
