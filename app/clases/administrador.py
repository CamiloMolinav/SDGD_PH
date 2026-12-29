from clases.excepciones import ParqueaderoNoPermitidoError
from clases.paquete import Paquete
from clases.solicitud import Solicitud
from clases.usuario import Usuario
from clases.excepciones import ErrorSDGD

 
 
class Administrador(Usuario):
    rol = "administrador"
 
    def ver_herramientas(self):
        return ["Registrar paquete", "Entregar paquete",
                "Registrar cargo", "Consultar apartamento",
                "Asignar parqueadero", "Quitar parqueadero",
                "Enviar solicitud",
                "Responder solicitudes", "Registrar usuario",
                "Bloquear usuario", "Retirar persona"]
 
    def registrar_paquete(self, apto, descripcion):
        apto.paquetes.append(Paquete(descripcion))
 
    def registrar_cargo(self, apto, tipo, valor):
        apto.estado.registrar_cargo(tipo, valor)
 
    def enviar_solicitud(self, apto, tipo):
        apto.solicitudes.append(
            Solicitud(tipo, self.nombre, "propietario"))
 
    def responder_solicitud(self, solicitud, aprobada):
        if aprobada:
            solicitud.aprobar()
        else:
            solicitud.rechazar()
    
    
    def asignar_parqueadero(self, apto, cupo):
        if not apto.tiene_propietario():
            raise ParqueaderoNoPermitidoError(
                "No hay propietario registrado.")
        if not apto.estado.esta_al_dia():
            raise ParqueaderoNoPermitidoError(
                "El apartamento tiene deudas.")
        cupo.asignar(apto)
 
    def quitar_parqueadero(self, apto):
        if apto.parqueadero is None:
            raise ParqueaderoNoPermitidoError(
                "El apartamento no tiene parqueadero.")
        apto.parqueadero.liberar()
        apto.parqueadero = None
    
    def registrar_usuario(self, usuarios, nuevo, apto=None):
        if nuevo.documento in usuarios:
            raise ErrorSDGD("Ese documento ya está registrado.")
        if apto is not None and nuevo.rol in apto.personas:
            apto.agregar_persona(nuevo.rol, nuevo.nombre)
        usuarios[nuevo.documento] = nuevo
 
    def bloquear_usuario(self, usuario):
        if usuario is self:
            raise ErrorSDGD("No puedes bloquear tu propio usuario.")
        usuario.bloquear()
 
    def retirar_persona(self, usuarios, apto, rol):
        apto.eliminar_persona(rol)
        for usuario in usuarios.values():
            mismo_apto = usuario.apartamento == apto.obtener_clave()
            if usuario.rol == rol and mismo_apto:
                usuario.bloquear()
