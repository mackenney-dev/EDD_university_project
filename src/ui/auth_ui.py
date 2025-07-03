"""
Componentes de interfaz de usuario para autenticación - Versión moderna
"""
import tkinter as tk
from tkinter import ttk, messagebox
from src.config import FONTS, COLORS, SPACING, SIZES


class AuthUI:
    """Clase para manejar la interfaz de usuario de autenticación"""
    
    def __init__(self, app):
        self.app = app
        self.font_family = FONTS['family']
        self.bg_color = COLORS['bg']
        self.text_color = COLORS['text']

    def show_login_popup(self):
        login_win = tk.Toplevel(self.app)
        login_win.title("Iniciar Sesión")
        login_win.geometry("350x250")
        login_win.resizable(False, False)
        login_win.transient(self.app)
        login_win.grab_set()

        frame = ttk.Frame(login_win, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="ID de Usuario:").pack(anchor="w", pady=(0, 5))
        self.var_id = tk.StringVar()
        ttk.Entry(frame, textvariable=self.var_id).pack(fill="x", pady=(0, 15))

        ttk.Label(frame, text="Contraseña:").pack(anchor="w", pady=(0, 5))
        self.var_password = tk.StringVar()
        ttk.Entry(frame, textvariable=self.var_password, show="*").pack(fill="x", pady=(0, 15))

        ttk.Button(frame, text="Iniciar Sesión", command=lambda: self.validate_login(login_win)).pack(fill="x", pady=(10, 0))

    def validate_login(self, win):
        user_id = self.var_id.get().strip()
        password = self.var_password.get().strip()
        if not user_id or not password:
            messagebox.showwarning("Campos requeridos", "Por favor ingrese ID y contraseña.")
            return
        
        # Determinar tipo de usuario basado en el ID
        user_type = None
        if user_id.startswith('1'):  # Clientes empiezan con 1
            user_type = "cliente"
        elif user_id.startswith('2'):  # Empleados empiezan con 2
            user_type = "empleado"
        elif user_id.startswith('3'):  # Administradores empiezan con 3
            user_type = "administrador"
        else:
            # Si no se puede determinar, probar todos los tipos
            user_type = "unknown"
        
        # Validar según el tipo detectado
        if user_type == "cliente":
            cliente = self.app.auth_manager.validate_cliente(user_id, None, password)
            if cliente:
                if isinstance(cliente, tuple):
                    cliente = cliente[0]
                self.app.current_user = cliente
                self.app.user_type = "cliente"
                self._complete_login(win, "cliente")
                return
        elif user_type == "empleado":
            empleado = self.app.auth_manager.validate_empleado(user_id, None, password)
            if empleado:
                if isinstance(empleado, tuple):
                    empleado = empleado[0]
                self.app.current_user = empleado
                self.app.user_type = "empleado"
                self._complete_login(win, "empleado")
                return
        elif user_type == "administrador":
            admin = self.app.auth_manager.validate_admin(user_id, None, password)
            if admin:
                if isinstance(admin, tuple):
                    admin = admin[0]
                self.app.current_user = admin
                self.app.user_type = "administrador"
                self._complete_login(win, "administrador")
                return
        
        # Si no se pudo determinar el tipo o la validación falló, probar todos los tipos
        if user_type == "unknown":
            # Probar como cliente
            cliente = self.app.auth_manager.validate_cliente(user_id, None, password)
            if cliente:
                if isinstance(cliente, tuple):
                    cliente = cliente[0]
                self.app.current_user = cliente
                self.app.user_type = "cliente"
                self._complete_login(win, "cliente")
                return
            
            # Probar como empleado
            empleado = self.app.auth_manager.validate_empleado(user_id, None, password)
            if empleado:
                if isinstance(empleado, tuple):
                    empleado = empleado[0]
                self.app.current_user = empleado
                self.app.user_type = "empleado"
                self._complete_login(win, "empleado")
                return
            
            # Probar como admin
            admin = self.app.auth_manager.validate_admin(user_id, None, password)
            if admin:
                if isinstance(admin, tuple):
                    admin = admin[0]
                self.app.current_user = admin
                self.app.user_type = "administrador"
                self._complete_login(win, "administrador")
                return
        
        messagebox.showerror("Error de autenticación", "ID o contraseña incorrectos.")

    def _complete_login(self, win, user_type):
        """Completar el proceso de login"""
        win.destroy()
        # Actualizar botones del header
        self.app.btn_login.pack_forget()
        self.app.btn_logout.pack(side="right")
        # Mostrar menú correspondiente
        self.app.show_menu(user_type)
