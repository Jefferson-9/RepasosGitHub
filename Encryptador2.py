from cryptography.fernet import Fernet
import base64
import hashlib
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox


# ================== CLASE ENCRIPTADOR ==================
class Encriptador:
    def __init__(self, clave_password=None):
        if clave_password:
            self.clave = self._generar_clave_desde_password(clave_password)
        else:
            self.clave = Fernet.generate_key()
        self.cipher = Fernet(self.clave)

    def _generar_clave_desde_password(self, password):
        password_bytes = password.encode()
        hash_obj = hashlib.sha256(password_bytes)
        key = base64.urlsafe_b64encode(hash_obj.digest())
        return key

    def encriptar(self, mensaje):
        try:
            mensaje_bytes = mensaje.encode()
            mensaje_encriptado = self.cipher.encrypt(mensaje_bytes)
            return mensaje_encriptado.decode()
        except Exception as e:
            return f"Error al encriptar: {str(e)}"

    def desencriptar(self, mensaje_encriptado):
        try:
            mensaje_encriptado_bytes = mensaje_encriptado.encode()
            mensaje_desencriptado = self.cipher.decrypt(mensaje_encriptado_bytes)
            return mensaje_desencriptado.decode()
        except Exception as e:
            return f"Error al desencriptar: {str(e)}"

    def obtener_clave(self):
        return self.clave.decode()


# ================== INTERFAZ GRÁFICA ==================
class App(ttk.Window):
    def __init__(self):
        super().__init__(themename="darkly")  # Puedes probar otros: "cyborg", "minty", "superhero", "journal"
        self.title("🔐 Encriptador de Mensajes")
        self.geometry("800x600")
        self.resizable(False, False)

        self.encriptador = None

        self.crear_interfaz_inicio()

    def crear_interfaz_inicio(self):
        # Limpiar ventana
        for widget in self.winfo_children():
            widget.destroy()

        frame = ttk.Frame(self, padding=30)
        frame.pack(expand=True)

        ttk.Label(frame, text="🔐 ENCRIPTADOR DE MENSAJES", font=("Segoe UI", 20, "bold")).pack(pady=10)
        ttk.Label(frame, text="Elige cómo deseas crear tu clave:", font=("Segoe UI", 12)).pack(pady=10)

        ttk.Button(frame, text="Usar contraseña personalizada", bootstyle=INFO, command=self.usar_password).pack(pady=10)
        ttk.Button(frame, text="Generar clave aleatoria", bootstyle=SUCCESS, command=self.generar_clave).pack(pady=10)

    def usar_password(self):
        self.password_window("Ingresa tu contraseña:")

    def password_window(self, mensaje):
        top = ttk.Toplevel(self)
        top.title("Contraseña personalizada")
        top.geometry("400x200")
        top.resizable(False, False)

        ttk.Label(top, text=mensaje, font=("Segoe UI", 12)).pack(pady=10)
        entry = ttk.Entry(top, show="*", width=30)
        entry.pack(pady=10)

        def confirmar():
            password = entry.get().strip()
            if not password:
                messagebox.showwarning("Advertencia", "La contraseña no puede estar vacía.")
                return
            self.encriptador = Encriptador(clave_password=password)
            messagebox.showinfo("Listo", "Encriptador creado con tu contraseña.")
            top.destroy()
            self.crear_interfaz_principal()

        ttk.Button(top, text="Confirmar", bootstyle=PRIMARY, command=confirmar).pack(pady=10)

    def generar_clave(self):
        self.encriptador = Encriptador()
        clave = self.encriptador.obtener_clave()
        messagebox.showinfo("Clave generada", f"Guarda esta clave:\n\n{clave}")
        self.crear_interfaz_principal()

    def crear_interfaz_principal(self):
        for widget in self.winfo_children():
            widget.destroy()

        frame = ttk.Frame(self, padding=20)
        frame.pack(fill=BOTH, expand=True)

        ttk.Label(frame, text="🔒 Encriptador / Desencriptador", font=("Segoe UI", 18, "bold")).pack(pady=10)

        # Text area
        self.text_input = ttk.Text(frame, height=8, width=80, font=("Consolas", 11))
        self.text_input.pack(pady=10)

        ttk.Button(frame, text="Encriptar", bootstyle=SUCCESS, command=self.encriptar_texto).pack(side=LEFT, padx=20)
        ttk.Button(frame, text="Desencriptar", bootstyle=INFO, command=self.desencriptar_texto).pack(side=LEFT, padx=20)
        ttk.Button(frame, text="Ver Clave", bootstyle=WARNING, command=self.mostrar_clave).pack(side=LEFT, padx=20)
        ttk.Button(frame, text="Salir", bootstyle=DANGER, command=self.quit).pack(side=RIGHT, padx=20)

        ttk.Label(frame, text="Resultado:", font=("Segoe UI", 12, "bold")).pack(pady=(30, 5))

        self.text_output = ttk.Text(frame, height=8, width=80, font=("Consolas", 11))
        self.text_output.pack(pady=5)

    def encriptar_texto(self):
        mensaje = self.text_input.get("1.0", "end").strip()
        if not mensaje:
            messagebox.showwarning("Advertencia", "No puedes encriptar un texto vacío.")
            return
        resultado = self.encriptador.encriptar(mensaje)
        self.text_output.delete("1.0", "end")
        self.text_output.insert("1.0", resultado)

    def desencriptar_texto(self):
        mensaje_encriptado = self.text_input.get("1.0", "end").strip()
        if not mensaje_encriptado:
            messagebox.showwarning("Advertencia", "No puedes desencriptar un texto vacío.")
            return
        resultado = self.encriptador.desencriptar(mensaje_encriptado)
        self.text_output.delete("1.0", "end")
        self.text_output.insert("1.0", resultado)

    def mostrar_clave(self):
        clave = self.encriptador.obtener_clave()
        messagebox.showinfo("Clave actual", f"Tu clave es:\n\n{clave}")


# ================== EJECUCIÓN ==================
if __name__ == "__main__":
    app = App()
    app.mainloop()