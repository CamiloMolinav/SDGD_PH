from pathlib import Path
import shutil
import tkinter as tk
from tkinter import messagebox
from app.datos.almacenamiento_json import cargar_datos, guardar_datos

BASE_DIR = Path(__file__).resolve().parent
RUTA_DATOS = BASE_DIR / "datos_sdgd.json"
RUTA_BAK = BASE_DIR / "datos_sdgd.bak.json"

def ejecutar_gui(apt_id: str = "101"):
    root = tk.Tk()
    root.title("SDGD_PH - Pruebas")
    estado = tk.StringVar(value="Listo")

    def registrar_sobre():
        data = cargar_datos()
        paquetes = data["apartamentos"][apt_id]["paquetes"]
        if "Sobre" not in paquetes:
            paquetes.append("Sobre")
        guardar_datos(data)
        estado.set("Paquete Sobre registrado.")
        messagebox.showinfo("Confirmación", "Paquete Sobre registrado.")

    def registrar_multa():
        data = cargar_datos()
        fin = data["apartamentos"][apt_id]["estado_financiero"]
        fin["multas"] = int(fin.get("multas", 0)) + 50000
        guardar_datos(data)
        estado.set("Cargo registrado.")
        messagebox.showinfo("Confirmación", "Cargo registrado.")

    def consultar_saldo():
        data = cargar_datos()
        fin = data["apartamentos"][apt_id]["estado_financiero"]
        total = fin["cuotas"] + fin["cargos_parqueadero"] + fin["multas"]
        estado.set(f"Saldo: {total}")
        messagebox.showinfo("Saldo", f"Saldo actual: {total}")

    def retirar_arrendatario():
        data = cargar_datos()
        data["apartamentos"][apt_id]["arrendatario"] = None
        guardar_datos(data)
        estado.set("Arrendatario retirado.")
        messagebox.showinfo("Confirmación", "Arrendatario retirado.")

    def ver_json():
        win = tk.Toplevel(root)
        win.title("datos_sdgd.json")
        texto = tk.Text(win, width=52, height=18)
        texto.pack(padx=8, pady=8)
        texto.insert("1.0", RUTA_DATOS.read_text(encoding="utf-8-sig"))
        texto.config(state="disabled")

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
