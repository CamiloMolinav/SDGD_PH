from clases.solicitud import Solicitud
from clases.usuario import Usuario
 
# Clase Invitado
class Invitado(Usuario):
    rol = "invitado"

    # Definimos el metodo ver_herramientas para poder ver las herramientas disponibles para el invitado.
    def ver_herramientas(self):
        return ["Consultar parqueadero"]
    
    # Definimos el metodo consultar_parqueadero para poder consultar el parqueadero asignado a un apartamento.
    def consultar_parqueadero(self, apto):
        if apto.parqueadero is None:
            return "El apartamento no tiene parqueadero."
        return f"Parqueadero asignado: {apto.parqueadero.numero}"
        
# Clase Arrendatario
class Arrendatario(Usuario):
    rol = "arrendatario"
    # Definimos el metodo ver_herramientas para poder ver las herramientas disponibles para el arrendatario.

    def ver_herramientas(self):
        return ["Enviar solicitud", "Consultar apartamento",
                "Consultar historial"]
    
    # Definimos el metodo enviar_solicitud para poder enviar una solicitud al administrador.
    def enviar_solicitud(self, apto, tipo):
        apto.solicitudes.append(
            Solicitud(tipo, self.nombre, "propietario"))
        
    # Definimos el metodo consultar_historial para poder consultar el historial de solicitudes enviadas por el arrendatario.
    def consultar_historial(self, apto):
        return [s for s in apto.solicitudes if s.remitente == self.nombre]
        
# Clase Propietario   
class Propietario(Usuario):
    rol = "propietario"

    # Definimos el metodo ver_herramientas para poder ver las herramientas disponibles para el propietario.
    def ver_herramientas(self):
        return ["Enviar solicitud", "Revisar solicitudes",
                "Consultar saldo", "Pagar administración",
                "Consultar apartamento", "Consultar historial"]
    
    # Definimos el metodo enviar_solicitud para poder enviar una solicitud al administrador.
    def enviar_solicitud(self, apto, tipo):
        apto.solicitudes.append(
            Solicitud(tipo, self.nombre, "administrador"))
        
    # Definimos el metodo pagar_administracion para poder pagar la administración del apartamento.
    def revisar_solicitud(self, solicitud, aprobada):
        if aprobada:
            solicitud.aprobar()
        else:
            solicitud.rechazar()
            
    # Definimos el metodo consultar_saldo para poder consultar el saldo del estado financiero del apartamento.
    def pagar_administracion(self, apto, valor):
        apto.estado.registrar_pago(valor)

    # Definimos el metodo consultar_saldo para poder consultar el saldo del estado financiero del apartamento.
    def consultar_historial(self, apto):
        return [s for s in apto.solicitudes if s.remitente == self.nombre]     
