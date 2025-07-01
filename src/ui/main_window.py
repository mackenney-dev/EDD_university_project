"""
Ventana principal de ChileAutos
"""

import tkinter as tk
from tkinter import ttk, messagebox

from .catalog_window import CatalogWindow
from .client_window import ClientWindow
from .employee_window import EmployeeWindow
from .admin_window import AdminWindow

class MainWindow:
    """Ventana principal que maneja la navegación"""
    
    def __init__(self, root: tk.Tk, data_manager, config):
        """
        Inicializa la ventana principal
        
        Args:
            root: Ventana principal de Tkinter
            data_manager: Gestor de datos
            config: Configuración de la aplicación
        """
        self.root = root
        self.data_manager = data_manager
        self.config = config
        self.concesionaria = data_manager.get_concesionaria()
        self.current_window = None
        
        # Limpiar ventana principal
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Configurar ventana
        self.root.title(f"{self.config.app_name} - Sistema Principal")
        self.root.geometry("1200x800")
        self.root.configure(bg=self.config.get_color("background"))
        
        # Frame principal
        self.main_frame = tk.Frame(self.root, bg=self.config.get_color("background"))
        self.main_frame.pack(expand=True, fill="both")
        self.main_frame.grid_propagate(False)
        
        # Mostrar ventana según tipo de usuario
        self.show_user_interface()
    
    def show_user_interface(self):
        """Muestra la interfaz según el tipo de usuario"""
        usuario = self.concesionaria.get_usuario_actual()
        
        # Limpiar main_frame antes de volver a crear widgets
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        
        # Crear header con información del usuario y navegación
        self.setup_header(usuario)
        
        # Notebook para pestañas
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(expand=True, fill="both", padx=0, pady=0)
        
        # Pestaña principal: Catálogo de vehículos (SIEMPRE visible y PRIMERA)
        self.catalog_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.catalog_frame, text="Catálogo de Vehículos")
        
        # Crear ventana de catálogo
        self.catalog_window = CatalogWindow(self.catalog_frame, self.data_manager, self.config, public_mode=(usuario is None))
        
        # Si hay usuario logueado, mostrar pestañas específicas DESPUÉS del catálogo
        if usuario:
            tipo_usuario = usuario.get_tipo_usuario()
            if tipo_usuario == "cliente":
                self.setup_client_tabs()
            elif tipo_usuario == "empleado":
                self.setup_employee_tabs()
            elif tipo_usuario == "administrador":
                self.setup_admin_tabs()
            else:
                messagebox.showerror("Error", "Tipo de usuario no válido")
        
        # Asegurar que la primera pestaña (catálogo) esté seleccionada
        self.notebook.select(0)
    
    def setup_header(self, usuario):
        """Configura el header con información del usuario y navegación"""
        header_frame = tk.Frame(self.main_frame, bg=self.config.get_color("primary"))
        header_frame.pack(fill="x")
        
        user_info = tk.Frame(header_frame, bg=self.config.get_color("primary"))
        user_info.pack(side="left", padx=20, pady=10)
        
        if usuario:
            tipo_usuario = usuario.get_tipo_usuario().title()
            tk.Label(
                user_info,
                text=f"{tipo_usuario}: {usuario.nombre_completo}",
                font=self.config.get_font("body"),
                fg=self.config.get_color("white"),
                bg=self.config.get_color("primary")
            ).pack(side="left")
            if hasattr(usuario, 'cargo'):
                tk.Label(
                    user_info,
                    text=f" - {usuario.cargo}",
                    font=self.config.get_font("body"),
                    fg=self.config.get_color("white"),
                    bg=self.config.get_color("primary")
                ).pack(side="left")
            if hasattr(usuario, 'comision_total'):
                commission_info = tk.Frame(header_frame, bg=self.config.get_color("primary"))
                commission_info.pack(side="left", padx=20, pady=10)
                tk.Label(
                    commission_info,
                    text=f"Comisión Total: ${usuario.comision_total:,.0f}",
                    font=self.config.get_font("body"),
                    fg=self.config.get_color("white"),
                    bg=self.config.get_color("primary")
                ).pack(side="left")
        else:
            tk.Label(
                user_info,
                text="Catálogo público - Inicia sesión para comprar o vender",
                font=self.config.get_font("body"),
                fg=self.config.get_color("white"),
                bg=self.config.get_color("primary")
            ).pack(side="left")
        
        nav_frame = tk.Frame(header_frame, bg=self.config.get_color("primary"))
        nav_frame.pack(side="right", padx=20, pady=10)
        
        if usuario:
            logout_button = tk.Button(
                nav_frame,
                text="Cerrar Sesión",
                font=self.config.get_font("small"),
                fg=self.config.get_color("white"),
                bg=self.config.get_color("accent"),
                relief="flat",
                command=self.logout
            )
            logout_button.pack(side="right", padx=(10, 0))
        else:
            login_button = tk.Button(
                nav_frame,
                text="Iniciar Sesión",
                font=self.config.get_font("small"),
                fg=self.config.get_color("white"),
                bg=self.config.get_color("secondary"),
                relief="flat",
                command=self.go_to_login
            )
            login_button.pack(side="right", padx=(10, 0))
    
    def setup_client_tabs(self):
        """Configura las pestañas específicas para clientes"""
        # Pestaña de historial
        self.history_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.history_frame, text="Mi Historial")
        
        # Crear ventana de cliente para el historial
        self.client_window = ClientWindow(self.history_frame, self.data_manager, self.config)
    
    def setup_employee_tabs(self):
        """Configura las pestañas específicas para empleados"""
        # Pestaña de historial de ventas
        self.sales_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.sales_frame, text="Mis Ventas")
        
        # Pestaña de clientes
        self.clients_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.clients_frame, text="Clientes")
        
        # Crear ventana de empleado para las pestañas específicas
        self.employee_window = EmployeeWindow(self.sales_frame, self.data_manager, self.config)
    
    def setup_admin_tabs(self):
        """Configura las pestañas específicas para administradores"""
        # Pestaña de dashboard
        self.dashboard_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.dashboard_frame, text="Dashboard")
        
        # Crear ventana de administrador para el dashboard
        self.admin_window = AdminWindow(self.dashboard_frame, self.data_manager, self.config)
    
    def show(self):
        """Muestra la ventana principal"""
        self.show_user_interface()
    
    def logout(self):
        """Cierra sesión y vuelve al catálogo público"""
        if messagebox.askyesno("Confirmar", "¿Desea cerrar sesión?"):
            self.concesionaria.set_usuario_actual(None)
            # Recargar la interfaz para mostrar catálogo público
            self.show_user_interface()

    def go_to_login(self):
        """Muestra la ventana de login como popup modal"""
        login_popup = tk.Toplevel(self.root)
        login_popup.title("Iniciar Sesión")
        login_popup.geometry("400x500")
        login_popup.configure(bg=self.config.get_color("background"))
        login_popup.transient(self.root)
        login_popup.grab_set()
        
        def on_login_success(usuario):
            """Callback cuando el login es exitoso"""
            # Cerrar popup de login
            login_popup.destroy()
            # Recargar la interfaz principal con el usuario logueado
            self.show_user_interface()
        
        # Crear ventana de login
        from .login_window import LoginWindow
        LoginWindow(login_popup, self.data_manager, self.config, on_login_success) 