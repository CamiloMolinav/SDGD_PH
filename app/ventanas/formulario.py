import tkinter as tk
from tkinter import ttk
 
# Clase Formulario
class Formulario(tk.Toplevel):
    """Ventana con campos que sirve para cualquier registro."""
    # Atributos:
    # al_aceptar: callable 

    def __init__(self, padre, titulo, campos, al_aceptar):
        super().__init__(padre)
        self.title(titulo)
        self.resizable(False, False)
        self.transient(padre)
        self.al_aceptar = al_aceptar
        self.entradas = {}
    
        marco = ttk.Frame(self, padding=20)
        marco.grid()
        for fila, (nombre, opciones) in enumerate(campos.items()):
            ttk.Label(marco, text=nombre).grid(
                row=fila, column=0, sticky="w", pady=5, padx=(0, 10))
            if opciones:
                entrada = ttk.Combobox(marco, values=opciones,
                                       state="readonly", width=28)
                entrada.current(0)
            else:
                entrada = ttk.Entry(marco, width=31)
            entrada.grid(row=fila, column=1)
            self.entradas[nombre] = entrada
        ttk.Button(marco, text="Guardar", command=self.aceptar).grid(
            row=len(campos), columnspan=2, sticky="ew", pady=(14, 0))
        
    # Definimos el metodo aceptar para poder aceptar los datos ingresados en el formulario y cerrar la ventana.
    def aceptar(self):
        valores = {nombre: entrada.get().strip()
                   for nombre, entrada in self.entradas.items()}
        if self.al_aceptar(valores):
            self.destroy()
