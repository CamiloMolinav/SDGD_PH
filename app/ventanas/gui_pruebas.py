from pathlib import Path
import shutil
import tkinter as tk
from tkinter import messagebox
from app.datos.almacenamiento_json import cargar_datos, guardar_datos


# Definimos la ruta del archivo de datos y del respaldo.
BASE_DIR = Path(__file__).resolve().parent
RUTA_DATOS = BASE_DIR / "datos_sdgd.json"
RUTA_BAK = BASE_DIR / "datos_sdgd.bak.json"


# Definimos la funcion ejecutar_gui para poder ejecutar la interfaz grafica de pruebas.
def ejecutar_gui(apt_id: str = "101"):
    root = tk.Tk()
    root.title("SDGD_PH - Pruebas")
    estado = tk.StringVar(value="Listo")

    # Definimos la funcion registrar_sobre para poder registrar un paquete tipo Sobre en el apartamento seleccionado.
    def registrar_sobre():
        data = cargar_datos()
        paquetes = data["apartamentos"][apt_id]["paquetes"]
        if "Sobre" not in paquetes:
            paquetes.append("Sobre")
        guardar_datos(data)
        estado.set("Paquete Sobre registrado.")
        messagebox.showinfo("Confirmación", "Paquete Sobre registrado.")

    # Definimos la funcion registrar_multa para poder registrar una multa de 50000 en el apartamento seleccionado.
    def registrar_multa():
        data = cargar_datos()
        fin = data["apartamentos"][apt_id]["estado_financiero"]
        fin["multas"] = int(fin.get("multas", 0)) + 50000
        guardar_datos(data)
        estado.set("Cargo registrado.")
        messagebox.showinfo("Confirmación", "Cargo registrado.")

    # Definimos la funcion consultar_saldo para poder consultar el saldo del estado financiero del apartamento seleccionado.
    def consultar_saldo():
        data = cargar_datos()
        fin = data["apartamentos"][apt_id]["estado_financiero"]
        total = fin["cuotas"] + fin["cargos_parqueadero"] + fin["multas"]
        estado.set(f"Saldo: {total}")
        messagebox.showinfo("Saldo", f"Saldo actual: {total}")

    # Definimos la funcion retirar_arrendatario para poder retirar el arrendatario del apartamento seleccionado.
    def retirar_arrendatario():
        data = cargar_datos()
        data["apartamentos"][apt_id]["arrendatario"] = None
        guardar_datos(data)
        estado.set("Arrendatario retirado.")
        messagebox.showinfo("Confirmación", "Arrendatario retirado.")

    # Definimos la funcion ver_json para poder ver el contenido del archivo de datos en una nueva ventana.
    def ver_json():
        win = tk.Toplevel(root)
        win.title("datos_sdgd.json")
        texto = tk.Text(win, width=52, height=18)
        texto.pack(padx=8, pady=8)
        texto.insert("1.0", RUTA_DATOS.read_text(encoding="utf-8-sig"))
        texto.config(state="disabled")
        
    # Definimos la funcion reset_json para poder restaurar el archivo de datos desde el respaldo .bak.
    def reset_json():
        if RUTA_BAK.exists():
            shutil.copyfile(RUTA_BAK, RUTA_DATOS)
            estado.set("JSON restaurado desde .bak")
            messagebox.showinfo("Reset", "JSON restaurado.")
        else:
            messagebox.showwarning("Reset", "No existe datos_sdgd.bak.json")

    for texto, cmd in [
        ("Registrar paquete Sobre", registrar_sobre),
        ("Registrar multa 50000", registrar_multa),
        ("Consultar saldo", consultar_saldo),
        ("Retirar arrendatario", retirar_arrendatario),
        ("Ver JSON en nueva ventana", ver_json),
        ("Restaurar respaldo (.bak)", reset_json),
    ]:
        tk.Button(root, text=texto, command=cmd, width=28).pack(pady=3)

    tk.Label(root, textvariable=estado).pack(pady=8)
    root.mainloop()

if __name__ == "__main__":
    ejecutar_gui()
