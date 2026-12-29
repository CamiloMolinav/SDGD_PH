from datetime import datetime
 
from clases.apartamento import Apartamento
from clases.estado_financiero import EstadoFinanciero
from clases.paquete import Paquete
from clases.parqueadero import Parqueadero
from clases.solicitud import Solicitud
from clases.administrador import Administrador
from clases.excepciones import CredencialesInvalidasError
from clases.roles import Arrendatario, Invitado, Propietario

# Clase Conjunto
class Conjunto:
    """Une las clases del programa con el archivo de datos."""
 
    CUPOS = 20
    ROLES = {
        "administrador": Administrador,
        "propietario": Propietario,
        "arrendatario": Arrendatario,
        "invitado": Invitado,
    }
    # Atributos:
    # usuarios: dict
    # apartamentos: dict

    def __init__(self, almacenamiento):
        self._almacenamiento = almacenamiento
        self.usuarios = {}
        self.apartamentos = {}
        self.parqueaderos = {
            n: Parqueadero(n) for n in range(1, self.CUPOS + 1)}
        datos = almacenamiento.cargar()
        for clave, d in datos.get("apartamentos", {}).items():
            self.apartamentos[clave] = self._leer_apartamento(clave, d)
        for documento, d in datos.get("usuarios", {}).items():
            self.usuarios[documento] = self._leer_usuario(documento, d)

    # Definimos el metodo _leer_apartamento para poder leer los datos de un apartamento desde el archivo de almacenamiento.
    def _leer_apartamento(self, clave, d):
        torre, numero = clave[1:].split("-")
        apto = Apartamento(torre, numero)
        apto.personas["propietario"] = d["propietario"]
        apto.personas["arrendatario"] = d["arrendatario"]
        apto.estado = EstadoFinanciero(**d["estado_financiero"])
        if d["parqueadero"] is not None:
            self.parqueaderos[d["parqueadero"]].asignar(apto)
        for s in d["solicitudes"]:
            fecha = datetime.fromisoformat(s["fecha"])
            apto.solicitudes.append(Solicitud(
                s["tipo"], s["remitente"], s["destinatario"],
                fecha, s["estado"]))
        for p in d["paquetes"]:
            fecha = datetime.fromisoformat(p["fecha_llegada"])
            apto.paquetes.append(Paquete(
                p["descripcion"], fecha, p["entregado"]))
        return apto
    
    # Definimos el metodo _leer_usuario para poder leer los datos de un usuario desde el archivo de almacenamiento.
    def _leer_usuario(self, documento, d):
        clase = self.ROLES[d["rol"]]
        return clase(documento, d["nombre"], d["contacto"],
                     d["clave_acceso"], d["apartamento"], d["activo"])
    # Definimos el metodo autenticar para poder autenticar a un usuario con su documento y clave de acceso.
    def autenticar(self, documento, clave):
        if documento not in self.usuarios:
            raise CredencialesInvalidasError("Usuario o clave incorrectos.")
        usuario = self.usuarios[documento]
        usuario.iniciar_sesion(clave)
        return usuario
    
    # Definimos el metodo registrar_usuario para poder registrar un nuevo usuario en el conjunto.
    def guardar(self):
        self._almacenamiento.guardar({
            "usuarios": {
                documento: self._escribir_usuario(u)
                for documento, u in self.usuarios.items()},
            "apartamentos": {
                clave: self._escribir_apartamento(a)
                for clave, a in self.apartamentos.items()},
        })

    # Definimos el metodo _escribir_usuario para poder escribir los datos de un usuario en el archivo de almacenamiento.
    def _escribir_usuario(self, u):
        return {
            "rol": u.rol,
            "nombre": u.nombre,
            "contacto": u.contacto,
            "clave_acceso": u.clave_acceso,
            "apartamento": u.apartamento,
            "activo": u.activo,
        }
    
    # Definimos el metodo _escribir_apartamento para poder escribir los datos de un apartamento en el archivo de almacenamiento.
    def _escribir_apartamento(self, a):
        cupo = a.parqueadero
        return {
            "propietario": a.personas["propietario"],
            "arrendatario": a.personas["arrendatario"],
            "parqueadero": cupo.numero if cupo else None,
            "estado_financiero": a.estado.detalle(),
            "solicitudes": [{
                "tipo": s.tipo,
                "remitente": s.remitente,
                "destinatario": s.destinatario,
                "fecha": s.fecha.isoformat(timespec="seconds"),
                "estado": s.estado,
            } for s in a.solicitudes],
            "paquetes": [{
                "descripcion": p.descripcion,
                "fecha_llegada": p.fecha_llegada.isoformat(
                    timespec="seconds"),
                "entregado": p.entregado,
            } for p in a.paquetes],
        }
