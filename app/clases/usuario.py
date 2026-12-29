import hashlib
import os
from abc import ABC, abstractmethod
 
from clases.excepciones import CredencialesInvalidasError
from clases.excepciones import UsuarioBloqueadoError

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
        
    @abstractmethod
    def ver_herramientas(self):
        pass
        
    @staticmethod
    def proteger_clave(clave, sal=None):
        sal = sal or os.urandom(16).hex()
        codigo = hashlib.pbkdf2_hmac(
            "sha256", clave.encode(), sal.encode(), 200_000)
        return f"{sal}${codigo.hex()}"
        
    
    def iniciar_sesion(self, clave):
        sal = self._clave_acceso.split("$")[0]
        if self.proteger_clave(clave, sal) != self._clave_acceso:
            raise CredencialesInvalidasError("Usuario o clave incorrectos.")
        if not self._activo:
            raise UsuarioBloqueadoError("Este usuario está bloqueado.")
