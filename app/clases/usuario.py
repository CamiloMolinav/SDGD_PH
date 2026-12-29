from abc import ABC, abstractmethod
import hashlib
from clases.excepciones import CredencialesInvalidasError


class Usuario(ABC):
    """Lo que tienen en común todas las personas del sistema."""

    rol = ""

    def __init__(self, documento, nombre, contacto, clave_acceso,
                 apartamento=None, activo=True):
        self.documento = documento
        self.nombre = nombre
        self.contacto = contacto
        self.apartamento = apartamento
        self._clave_acceso = clave_acceso
        self._activo = activo

    @property
    def clave_acceso(self):
        return self._clave_acceso

    @property
    def activo(self):
        return self._activo

    def bloquear(self):
        self._activo = False
    
    def iniciar_sesion(self, clave):
        if not self._activo:
            raise CredencialesInvalidasError("El usuario está bloqueado.")
        if self.proteger_clave(clave) != self._clave_acceso:
            raise CredencialesInvalidasError("Usuario o clave incorrectos.")
        return True

    @staticmethod
    def proteger_clave(clave):
        return hashlib.sha256(clave.encode("utf-8")).hexdigest()

    @abstractmethod
    def ver_herramientas(self):
        pass
from abc import ABC, abstractmethod
import hashlib


class Usuario(ABC):
    """Lo que tienen en común todas las personas del sistema."""

    rol = ""

    def __init__(self, documento, nombre, contacto, clave_acceso,
                 apartamento=None, activo=True):
        self.documento = documento
        self.nombre = nombre
        self.contacto = contacto
        self.apartamento = apartamento
        self._clave_acceso = clave_acceso
        self._activo = activo

    @property
    def clave_acceso(self):
        return self._clave_acceso

    @property
    def activo(self):
        return self._activo

    def bloquear(self):
        self._activo = False

    @staticmethod
    def proteger_clave(clave):
        return hashlib.sha256(clave.encode("utf-8")).hexdigest()

    @abstractmethod
    def ver_herramientas(self):
        pass