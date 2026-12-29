class ErrorSDGD(Exception):
    """Base de los errores del sistema."""
 

class ParqueaderoNoPermitidoError(ErrorSDGD):
    """El apartamento no cumple las reglas."""
    
class ParqueaderoOcupadoError(ErrorSDGD):
    """El parqueadero ya es de otro apartamento."""
 
 
class CargoInvalidoError(ErrorSDGD):
    """El valor de un cargo o un pago no es válido."""
 
 
class DatosDanadosError(ErrorSDGD):
    """El archivo de datos no se puede leer."""
 
 
class CredencialesInvalidasError(ErrorSDGD):
    """El usuario o la clave no coinciden."""
 
 
class UsuarioBloqueadoError(ErrorSDGD):
    """La persona no tiene permitido entrar."""
    
