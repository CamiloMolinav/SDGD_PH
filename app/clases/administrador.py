from clases.excepciones import ParqueaderoNoPermitidoError
from clases.paquete import Paquete
from clases.solicitud import Solicitud
from clases.usuario import Usuario
from clases.excepciones import ErrorSDGD

 
# Clase Administrador
class Administrador(Usuario):
    rol = "administrador"
    # Definimos el metodo ver_herramientas para poder ver las herramientas disponibles para el administrador.
    def ver_herramientas(self):
        return ["Registrar paquete", "Entregar paquete",
                "Registrar cargo", "Consultar apartamento",
                "Asignar parqueadero", "Quitar parqueadero",
                "Enviar solicitud",
                "Responder solicitudes", "Registrar usuario",
                "Bloquear usuario", "Retirar persona"]
# Definimos los metodos de la clase Administrador para poder registrar paquetes, cargos, solicitudes, asignar y quitar parqueaderos, registrar y bloquear usuarios y retirar personas.
    def registrar_paquete(self, apto, descripcion):
        apto.paquetes.append(Paquete(descripcion))
# Definimos el metodo entregar_paquete para poder entregar un paquete a un apartamento.
    def registrar_cargo(self, apto, tipo, valor):
        apto.estado.registrar_cargo(tipo, valor)
# Definimos el metodo consultar_apartamento para poder consultar el estado financiero de un apartamento.
    def enviar_solicitud(self, apto, tipo):
        apto.solicitudes.append(
            Solicitud(tipo, self.nombre, "propietario"))
# Definimos el metodo responder_solicitud para poder aprobar o rechazar una solicitud.
    def responder_solicitud(self, solicitud, aprobada):
        if aprobada:
            solicitud.aprobar()
        else:
            solicitud.rechazar()
# Definimos el metodo asignar_parqueadero para poder asignar un parqueadero a un apartamento.
    def asignar_parqueadero(self, apto, cupo):
        if not apto.tiene_propietario():
            raise ParqueaderoNoPermitidoError(
                "No hay propietario registrado.")
        if not apto.estado.esta_al_dia():
            raise ParqueaderoNoPermitidoError(
                "El apartamento tiene deudas.")
        cupo.asignar(apto)
# Definimos el metodo quitar_parqueadero para poder quitar un parqueadero a un apartamento.
    def quitar_parqueadero(self, apto):
        if apto.parqueadero is None:
            raise ParqueaderoNoPermitidoError(
                "El apartamento no tiene parqueadero.")
        apto.parqueadero.liberar()
        apto.parqueadero = None
# Definimos el metodo registrar_usuario para poder registrar un usuario en el conjunto y en el apartamento.
    def registrar_usuario(self, usuarios, nuevo, apto=None):
        if nuevo.documento in usuarios:
            raise ErrorSDGD("Ese documento ya está registrado.")
        if apto is not None and nuevo.rol in apto.personas:
            apto.agregar_persona(nuevo.rol, nuevo.nombre)
        usuarios[nuevo.documento] = nuevo
# Definimos el metodo bloquear_usuario para poder bloquear un usuario del conjunto.
    def bloquear_usuario(self, usuario):
        if usuario is self:
            raise ErrorSDGD("No puedes bloquear tu propio usuario.")
        usuario.bloquear()
#Definimos el metodo retirar_persona para poder retirar una persona de un apartamento y bloquear su usuario en el conjunto.
    def retirar_persona(self, usuarios, apto, rol):
        apto.eliminar_persona(rol)
        for usuario in usuarios.values():
            mismo_apto = usuario.apartamento == apto.obtener_clave()
            if usuario.rol == rol and mismo_apto:
                usuario.bloquear()
