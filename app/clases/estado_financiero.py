from clases.excepciones import CargoInvalidoError


# Clase EstadoFinanciero

class EstadoFinanciero:
    """Las cuentas de un apartamento."""
    # Atributos:
    # cargos: dict 

    def  __init__ (self, cuotas = 0, cargos_parqueadero = 0 ,multas = 0):
        self._cargos = {
            "cuotas": cuotas ,
            "cargos_parqueadero": cargos_parqueadero,
            "multas": multas,
        }
    def consultar_saldo(self):
        return sum(self._cargos.values())
    
    # Definimos el metodo esta_al_dia para poder verificar si el apartamento esta al dia con sus pagos.   
    def esta_al_dia(self):
        return self.consultar_saldo()==0
    
    # Definimos el metodo registrar_cargo para poder registrar un cargo al estado financiero del apartamento.
    def registrar_cargo(self, tipo, valor):
        if tipo not in self._cargos:
            raise CargoInvalidoError("Ese tipo de cargo no existe.")
        if valor <= 0:
            raise CargoInvalidoError("El cargo debe ser mayor que cero.")
        self._cargos[tipo] += valor

    # Definimos el metodo registrar_pago para poder registrar un pago al estado financiero del apartamento.
    def registrar_pago(self, valor):
        if valor <= 0 or valor > self.consultar_saldo():
            raise CargoInvalidoError("El pago debe estar entre 1 y el saldo.")
        for tipo, deuda in self._cargos.items():
            abono = min(deuda, valor)
            self._cargos[tipo] -= abono
            valor -= abono
            
    # Definimos el metodo detalle para poder ver el detalle de los cargos del estado financiero del apartamento.
    def detalle(self):
        return dict(self._cargos)
    
