#Creamos una clase que registra las cuentas de un apartamento y totaliza los saldos adicional aprendemos que __init__ es el constructor: se ejecuta solo, cada vez que creas un objeto.

#Traemos la excepcion que aplica para este caso de uso

from clases.excepciones import CargoInvalidoError

class EstadoFinanciero:
    """Las cuentas de un apartamento"""

    #Definimos que las variables inicien en 0 para no registrar datos nulos es decir si un apartamento no cuenta con saldos en cada campo este es igual a 0

    def _init__(self, cuotas=0, multas = 0,cargos_parqueadero = 0): 

        self._cargos ={
        "cuotas": cuotas,
        "cargos parqueadero": cargos_parqueadero,
        "multas": multas,
        }

    def consultas_saldo(self):
        return sum(self._cargos.values())

    def esta_al_dia(self):
        return self.consultas_saldo() == 0

    def registrar_cargo(self, tipo, valor):

        if tipo not in self._cargos:
            raise CargoInvalidoError("Ese tipo de cargo no existe")
        
        #raise lanza el error y detiene la acción. Por eso primero se revisa y al final se cambia el dato: si algo está mal, las cuentas quedan como estaban.
        
        if valor <= 0:
            raise CargoInvalidoError("El cargo deve ser un valor mayor a 0")
        self._cargos[tipo] += valor

    def registrar_pago(self, valor):

        if valor <= 0 or valor > self.consultar_saldo():
            raise CargoInvalidoError("El pago debe ser mayor a 0 y no puede superar el valor de saldo")
        for tipo, deuda in self._cargos.items():
            abono = min(deuda, valor)
            self._cargos[tipo] -= abono
            valor -= abono
    def detalle(self):
        return dict(self._cargos)
    