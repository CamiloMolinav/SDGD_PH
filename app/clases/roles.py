from clases.solicitud import Solicitud
from clases.usuario import Usuario
 
 
class Invitado(Usuario):
    rol = "invitado"
 
    def ver_herramientas(self):
        return ["Consultar parqueadero"]
 
    def consultar_parqueadero(self, apto):
        if apto.parqueadero is None:
            return "El apartamento no tiene parqueadero."
        return f"Parqueadero asignado: {apto.parqueadero.numero}"
        

class Arrendatario(Usuario):
    rol = "arrendatario"
 
    def ver_herramientas(self):
        return ["Enviar solicitud", "Consultar apartamento",
                "Consultar historial"]
 
    def enviar_solicitud(self, apto, tipo):
        apto.solicitudes.append(
            Solicitud(tipo, self.nombre, "propietario"))
 
    def consultar_historial(self, apto):
        return [s for s in apto.solicitudes if s.remitente == self.nombre]
        
        
        
class Propietario(Usuario):
    rol = "propietario"
 
    def ver_herramientas(self):
        return ["Enviar solicitud", "Revisar solicitudes",
                "Consultar saldo", "Pagar administración",
                "Consultar apartamento", "Consultar historial"]
 
    def enviar_solicitud(self, apto, tipo):
        apto.solicitudes.append(
            Solicitud(tipo, self.nombre, "administrador"))
 
    def revisar_solicitud(self, solicitud, aprobada):
        if aprobada:
            solicitud.aprobar()
        else:
            solicitud.rechazar()
 
    def pagar_administracion(self, apto, valor):
        apto.estado.registrar_pago(valor)
 
    def consultar_historial(self, apto):
        return [s for s in apto.solicitudes if s.remitente == self.nombre]     
