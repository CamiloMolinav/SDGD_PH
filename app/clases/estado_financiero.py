from clases.excepciones import CargoInvalidoError

class EstadoFinanciero:
    """Las cuentas de un apartamento."""
    
    def  __init__ (self, cuotas = 0, cargos_parqueadero = 0 ,multas = 0):
        self._cargos = {
            "cuotas": cuotas ,
            "cargos_parqueadero": cargos_parqueadero,
            "multas": multas,
        }
    def consultar_saldo(self):
        return sum(self._cargos.values())
        
    def esta_al_dia(self):
        return self.consultar_saldo()==0
    
    def registrar_cargo(self, tipo, valor):
        if tipo not in self._cargos:
            raise CargoInvalidoError("Ese tipo de cargo no existe.")
        if valor <= 0:
            raise CargoInvalidoError("El cargo debe ser mayor que cero.")
        self._cargos[tipo] += valor
 
    def registrar_pago(self, valor):
        if valor <= 0 or valor > self.consultar_saldo():
            raise CargoInvalidoError("El pago debe estar entre 1 y el saldo.")
        for tipo, deuda in self._cargos.items():
            abono = min(deuda, valor)
            self._cargos[tipo] -= abono
            valor -= abono
 
    def detalle(self):
        return dict(self._cargos)
    
