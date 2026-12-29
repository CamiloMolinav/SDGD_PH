import tkinter as tk
from tkinter import messagebox, ttk
from clases.excepciones import ErrorSDGD
from ventanas.formulario import Formulario
from clases.usuario import Usuario
 
# Clase MenuPrincipal 
class MenuPrincipal(tk.Toplevel):
    """Muestra los botones que le corresponden a cada rol."""

    # atributos
    # inicio = None
    # conjunto = None

    def __init__(self, inicio, conjunto, usuario):
        super().__init__(inicio)
        self.inicio = inicio
        self.conjunto = conjunto
        self.usuario = usuario
        self.title(f"SDGD PH - {usuario.nombre}")
        self.resizable(False, False)
        self.protocol("WM_DELETE_WINDOW", self.cerrar_sesion)


        # Definimos un diccionario de acciones que contiene los nombres de las acciones y sus correspondientes métodos.
        self.acciones = {
            "Registrar paquete": self.registrar_paquete,
            "Registrar cargo": self.registrar_cargo,
            "Consultar saldo": self.consultar_saldo,
            "Consultar apartamento": self.consultar_apartamento,
            "Consultar parqueadero": self.consultar_parqueadero,
            "Retirar persona": self.retirar_persona,
            "Entregar paquete": self.entregar_paquete,
            "Asignar parqueadero": self.asignar_parqueadero,
            "Quitar parqueadero": self.quitar_parqueadero,
            "Pagar administración": self.pagar_administracion,
            "Enviar solicitud": self.enviar_solicitud,
            "Revisar solicitudes": self.revisar_solicitudes,
            "Responder solicitudes": self.revisar_solicitudes,
            "Consultar historial": self.consultar_historial,
            "Registrar usuario": self.registrar_usuario,
            "Bloquear usuario": self.bloquear_usuario,
        }
 
        marco = ttk.Frame(self, padding=24)
        marco.grid()
        ttk.Label(marco, text=f"Hola, {usuario.nombre}",
                  font=("Segoe UI", 15, "bold")).grid(sticky="w")
        ttk.Label(marco, text=f"Rol: {usuario.rol}").grid(
            sticky="w", pady=(0, 12))
        for nombre in usuario.ver_herramientas():
            accion = self.acciones.get(nombre, self.pendiente)
            ttk.Button(marco, text=nombre, width=34,
                       command=accion).grid(pady=3)
        ttk.Button(marco, text="Cerrar sesión", width=34,
                   command=self.cerrar_sesion).grid(pady=(14, 0))
        self.after(300, self.avisar_vencidos)

    # Definimos el metodo avisar para poder mostrar un mensaje de informacion al usuario.
    def avisar(self, texto):
        messagebox.showinfo("SDGD PH", texto, parent=self)
    # Definimos el metodo pendiente para poder mostrar un mensaje de informacion al usuario cuando una opcion no este disponible.
    def pendiente(self):
        self.avisar("Esta opción todavía no está lista.")
    # Definimos el metodo cerrar_sesion para poder cerrar la ventana del menu principal y volver a la ventana de inicio de sesion.
    def cerrar_sesion(self):
        self.destroy()
        self.inicio.deiconify()
    # Definimos el metodo registrar_paquete para poder abrir un formulario que permita registrar un paquete.    
    def registrar_paquete(self):
        Formulario(self, "Registrar paquete",
                   {"Apartamento": None, "Descripción": None},
                   self._guardar_paquete)
        
    # Definimos el metodo _guardar_paquete para poder guardar los datos ingresados en el formulario de registro de paquete.
    def _guardar_paquete(self, valores):
        try:
            apto = self.conjunto.apartamentos[valores["Apartamento"]]
            if not valores["Descripción"]:
                raise ErrorSDGD("Escribe la descripción del paquete.")
            self.usuario.registrar_paquete(apto, valores["Descripción"])
        except KeyError:
            self.avisar("Ese apartamento no existe.")
        except ErrorSDGD as error:
            self.avisar(str(error))
        else:
            self.conjunto.guardar()
            self.avisar("Paquete registrado.")
            return True
        return False
    
    # Definimos el metodo registrar_cargo para poder abrir un formulario que permita registrar un cargo.
    def registrar_cargo(self):
        Formulario(self, "Registrar cargo", {
            "Apartamento": None,
            "Tipo": ["multas", "cuotas", "cargos_parqueadero"],
            "Valor": None,
        }, self._guardar_cargo)

    # Definimos el metodo _guardar_cargo para poder guardar los datos ingresados en el formulario de registro de cargo.
    def _guardar_cargo(self, valores):
        conjunto, admin, avisar = self.conjunto, self.usuario, self.avisar
        apartamentos = conjunto.apartamentos
        clave, tipo = valores["Apartamento"], valores["Tipo"]
        texto_valor = valores["Valor"]
        try:
            apto = apartamentos[clave]
            valor = int(texto_valor)
            admin.registrar_cargo(apto, tipo, valor)
        except KeyError:
            avisar("Ese apartamento no existe.")
        except ValueError:
            avisar("El valor debe ser un número.")
        except ErrorSDGD as error:
            avisar(str(error))
        else:
            conjunto.guardar()
            avisar("Cargo registrado.")
            return True
        return False
    
    # Definimos el metodo mi_apartamento para poder obtener el apartamento del usuario logueado.
    def mi_apartamento(self):
        return self.conjunto.apartamentos[self.usuario.apartamento]
    
    # Definimos el metodo consultar_saldo para poder consultar el saldo del apartamento del usuario logueado.
    def consultar_saldo(self):
        apto = self.mi_apartamento()
        self.avisar(f"Saldo del apartamento {apto.obtener_clave()}: "
                    f"{apto.estado.consultar_saldo()}")
    # Definimos el metodo consultar_parqueadero para poder consultar el parqueadero del apartamento del usuario logueado.
    def consultar_parqueadero(self):
        self.avisar(self.usuario.consultar_parqueadero(
            self.mi_apartamento()))
        
    # Definimos el metodo consultar_apartamento para poder consultar el apartamento del usuario logueado o de otro apartamento si es administrador.
    def consultar_apartamento(self):
        if self.usuario.apartamento:
            self._mostrar_apartamento(
                {"Apartamento": self.usuario.apartamento})
            return
        Formulario(self, "Consultar apartamento",
                   {"Apartamento": list(self.conjunto.apartamentos)},
                   self._mostrar_apartamento)
    # Definimos el metodo _mostrar_apartamento para poder mostrar la informacion del apartamento seleccionado en el formulario de consulta de apartamento.
    def _mostrar_apartamento(self, valores):
        apto = self.conjunto.apartamentos[valores["Apartamento"]]
        cupo = apto.parqueadero
        pendientes = [p.descripcion for p in apto.paquetes
                      if not p.entregado]
        self.avisar("\n".join([
            f"Apartamento {apto.obtener_clave()}",
            f"Propietario: {apto.personas['propietario'] or 'sin registrar'}",
            f"Arrendatario: {apto.personas['arrendatario'] or 'sin registrar'}",
            f"Parqueadero: {cupo.numero if cupo else 'sin asignar'}",
            f"Saldo: {apto.estado.consultar_saldo()}",
            f"Paquetes por entregar: {', '.join(pendientes) or 'ninguno'}",
        ]))
        return True
    
    # Definimos el metodo ejecutar para poder ejecutar una accion y capturar sus errores, ademas de guardar los cambios si la accion fue exitosa.
    def ejecutar(self, accion, mensaje):
        """Hace una acción, captura sus errores y guarda si salió bien."""
        try:
            accion()
        except ValueError:
            self.avisar("El valor debe ser un número.")
        except ErrorSDGD as error:
            self.avisar(str(error))
        else:
            self.conjunto.guardar()
            self.avisar(mensaje)
            return True
        return False
    
    # Definimos el metodo elegir_apartamento para poder abrir un formulario que permita seleccionar un apartamento y realizar una accion con el.
    def elegir_apartamento(self, titulo, accion, mensaje, otros=None):
        """Formulario que pide un apartamento y hace una acción con él."""
        aptos = self.conjunto.apartamentos
        campos = {"Apartamento": list(aptos)} | (otros or {})
        Formulario(self, titulo, campos, lambda v: self.ejecutar(
            lambda: accion(aptos[v["Apartamento"]], v), mensaje))
        
    # Definimos el metodo retirar_persona para poder abrir un formulario que permita retirar una persona de un apartamento.
    def retirar_persona(self):
        self.elegir_apartamento(
            "Retirar persona",
            lambda apto, v: self.usuario.retirar_persona(
                self.conjunto.usuarios, apto, v["Rol"]),
            "Persona retirada.",
            {"Rol": ["arrendatario", "propietario"]})
        
    # Definimos el metodo asignar_parqueadero para poder abrir un formulario que permita asignar un parqueadero a un apartamento.
    def entregar_paquete(self):
        def entregar(apto, v):
            for paquete in apto.paquetes:
                if (paquete.descripcion == v["Descripción"]
                        and not paquete.entregado):
                    paquete.entregar()
                    return
            raise ErrorSDGD("No hay un paquete pendiente con ese nombre.")
 
        self.elegir_apartamento("Entregar paquete", entregar,
                                "Paquete entregado.", {"Descripción": None})
        
    # Definimos el metodo asignar_parqueadero para poder abrir un formulario que permita asignar un parqueadero a un apartamento.
    def asignar_parqueadero(self):
        libres = [n for n, cupo in self.conjunto.parqueaderos.items()
                  if cupo.disponible]
        if not libres:
            self.avisar("No hay parqueaderos disponibles.")
            return
        self.elegir_apartamento(
            "Asignar parqueadero",
            lambda apto, v: self.usuario.asignar_parqueadero(
                apto, self.conjunto.parqueaderos[int(v["Parqueadero"])]),
            "Parqueadero asignado.", {"Parqueadero": libres})
        
    # Definimos el metodo quitar_parqueadero para poder abrir un formulario que permita quitar un parqueadero de un apartamento.
    def quitar_parqueadero(self):
        self.elegir_apartamento(
            "Quitar parqueadero",
            lambda apto, v: self.usuario.quitar_parqueadero(apto),
            "Parqueadero liberado.")
        
    # Definimos el metodo pagar_administracion para poder abrir un formulario que permita pagar la administracion del apartamento del usuario logueado.
    def pagar_administracion(self):
        apto = self.mi_apartamento()
        saldo = apto.estado.consultar_saldo()
        Formulario(self, f"Pagar (saldo: {saldo})", {"Valor": None},
                   lambda v: self.ejecutar(
                       lambda: self.usuario.pagar_administracion(
                           apto, int(v["Valor"])), "Pago registrado."))
        
    # Definimos el metodo enviar_solicitud para poder abrir un formulario que permita enviar una solicitud desde el apartamento del usuario logueado.
    def enviar_solicitud(self):
        if self.usuario.apartamento:
            apto = self.mi_apartamento()
            Formulario(self, "Enviar solicitud", {"Solicitud": None},
                       lambda v: self.ejecutar(
                           lambda: self._enviar(apto, v),
                           "Solicitud enviada."))
        else:
            self.elegir_apartamento("Enviar solicitud", self._enviar,
                                    "Solicitud enviada.",
                                    {"Solicitud": None})
    # Definimos el metodo _enviar para poder enviar la solicitud ingresada en el formulario de envio de solicitud.
    def _enviar(self, apto, valores):
        if not valores["Solicitud"]:
            raise ErrorSDGD("Escribe qué necesitas.")
        self.usuario.enviar_solicitud(apto, valores["Solicitud"])

    # Definimos el metodo revisar_solicitudes para poder abrir un formulario que permita revisar las solicitudes pendientes del apartamento del usuario logueado o de todos los apartamentos si es administrador.
    def revisar_solicitudes(self):
        if self.usuario.apartamento:
            aptos = [self.mi_apartamento()]
            responder = self.usuario.revisar_solicitud
        else:
            aptos = self.conjunto.apartamentos.values()
            responder = self.usuario.responder_solicitud
        pendientes = {}
        for apto in aptos:
            for s in apto.solicitudes:
                if (s.destinatario == self.usuario.rol
                        and s.estado == "Pendiente"):
                    nombre = (f"{len(pendientes) + 1}. {s.tipo} - "
                              f"{s.remitente} ({apto.obtener_clave()})")
                    pendientes[nombre] = s
        if not pendientes:
            self.avisar("No hay solicitudes pendientes.")
            return
        Formulario(self, "Responder solicitud", {
            "Solicitud": list(pendientes),
            "Respuesta": ["Aprobar", "Rechazar"],
        }, lambda v: self.ejecutar(
            lambda: responder(pendientes[v["Solicitud"]],
                              v["Respuesta"] == "Aprobar"),
            "Respuesta guardada."))
        
    # Definimos el metodo consultar_historial para poder consultar el historial de solicitudes del apartamento del usuario logueado.
    def consultar_historial(self):
        historial = self.usuario.consultar_historial(self.mi_apartamento())
        lineas = [f"{s.fecha:%d/%m/%Y}  {s.tipo}: {s.estado}"
                  for s in historial]
        self.avisar("\n".join(lineas) or "Aún no tienes solicitudes.")
    
    # Definimos el metodo registrar_usuario para poder abrir un formulario que permita registrar un nuevo usuario en el conjunto.
    def registrar_usuario(self):
        Formulario(self, "Registrar usuario", {
            "Rol": ["propietario", "arrendatario",
                    "invitado", "administrador"],
            "Apartamento": list(self.conjunto.apartamentos),
            "Documento": None, "Nombre": None,
            "Contacto": None, "Clave": None,
        }, lambda v: self.ejecutar(
            lambda: self._crear_usuario(v), "Usuario registrado."))

    # Definimos el metodo _crear_usuario para poder crear un nuevo usuario con los datos ingresados en el formulario de registro de usuario.
    def _crear_usuario(self, v):
        if not (v["Documento"] and v["Nombre"] and v["Clave"]):
            raise ErrorSDGD("Documento, nombre y clave son obligatorios.")
        es_admin = v["Rol"] == "administrador"
        clave_apto = None if es_admin else v["Apartamento"]
        nuevo = self.conjunto.ROLES[v["Rol"]](
            v["Documento"], v["Nombre"], v["Contacto"],
            Usuario.proteger_clave(v["Clave"]), clave_apto)
        self.usuario.registrar_usuario(
            self.conjunto.usuarios, nuevo,
            self.conjunto.apartamentos.get(clave_apto))
        
    # Definimos el metodo bloquear_usuario para poder abrir un formulario que permita bloquear un usuario del conjunto.
    def bloquear_usuario(self):
        personas = {f"{u.documento} - {u.nombre}": u
                    for u in self.conjunto.usuarios.values() if u.activo}
        Formulario(self, "Bloquear usuario",
                   {"Usuario": list(personas)},
                   lambda v: self.ejecutar(
                       lambda: self.usuario.bloquear_usuario(
                           personas[v["Usuario"]]), "Usuario bloqueado."))
        
    # Definimos el metodo avisar_vencidos para poder mostrar un mensaje de informacion al usuario logueado sobre los paquetes que tienen mas de 72 horas de haber sido registrados y que no han sido entregados.
    def avisar_vencidos(self):
        propio = self.usuario.apartamento
        vencidos = [
            f"{clave}: {p.descripcion}"
            for clave, apto in self.conjunto.apartamentos.items()
            for p in apto.paquetes
            if p.esta_vencido() and propio in (None, clave)]
        if vencidos:
            self.avisar("Paquetes con más de 72 horas:\n"
                        + "\n".join(vencidos))
