import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from clases.excepciones import ErrorSDGD
from ventanas.menu import MenuPrincipal


 
 
# Clase VentanaInicio
class VentanaInicio(tk.Tk):
    """Pide el usuario y la clave."""
    # atributos
    # conjunto = None

    def __init__(self, conjunto):
        super().__init__()
        self.conjunto = conjunto
        self.title("SDGD PH")
        self.resizable(False, False)
 
        marco = ttk.Frame(self, padding=30)
        marco.grid()
        ttk.Label(marco, text="SDGD PH",
                  font=("Segoe UI", 20, "bold")).grid(columnspan=2)
        ttk.Label(marco, text="Usuario (documento)").grid(
            row=1, column=0, sticky="w", pady=8, padx=(0, 10))
        self.campo_usuario = ttk.Entry(marco, width=24)
        self.campo_usuario.grid(row=1, column=1)
        ttk.Label(marco, text="Clave").grid(row=2, column=0, sticky="w")
        self.campo_clave = ttk.Entry(marco, width=24, show="•")
        self.campo_clave.grid(row=2, column=1)
        self.boton = ttk.Button(marco, text="Entrar", command=self.entrar)
        self.boton.grid(row=3, columnspan=2, sticky="ew", pady=(16, 0))
        self.bind("<Return>", lambda evento: self.entrar())
        self.campo_usuario.focus()
        
    # Definimos el metodo entrar para poder autenticar al usuario y abrir el menu principal.
    def entrar(self):
        try:
            usuario = self.conjunto.autenticar(
            self.campo_usuario.get().strip(), self.campo_clave.get())
        except ErrorSDGD as error:
            messagebox.showerror("SDGD PH", str(error), parent=self)
            return
        self.campo_clave.delete(0, tk.END)
        self.withdraw()
        MenuPrincipal(self, self.conjunto, usuario)
