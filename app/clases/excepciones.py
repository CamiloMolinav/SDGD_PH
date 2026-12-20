# creamos la clase. Lo que va entre paréntesis es de quién hereda: al heredar de Exception, Python ya sabe que es un error.

class ErrorSDGD(Exception):
    """Base de los errores del Sistema SDGD"""

#Clases que agrupan los errores de la plataforma y eredan de Exception

class ParqueaderoNoPermitidoError(ErrorSDGD):
    """El apartamento no cumple con las reglas"""

class ParqueaderoOcupadoError(ErrorSDGD):
    """El parqueadero ya se encuentra registrado con otro apartamento"""

class CargoInvalidoError(ErrorSDGD):
    """El valor del cargo o pago ingresado no es válido"""

class DatosDanadosError(ErrorSDGD):
    """El archivo de datos no es legible o está dañado"""

class CredencialesInvalidasError(ErrorSDGD):
    """El usuario no coicide con algún registro de la base de datos"""

class UsuarioBloqueadoError(ErrorSDGD):
    """La persona no cuenta con un registro activo en sistema"""
