"""
Ventana de login unificada para la concesionaria
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable

class LoginWindow:
    """Ventana de login unificada"""
    
    def __init__(self, root, data_manager, config, on_login_success: Callable[[object], None] | None = None):
        """
        Inicializa la ventana de login
        
        Args:
            root: Ventana principal de Tkinter o Toplevel
            data_manager: Gestor de datos
            config: Configuración de la aplicación
            on_login_success: Callback cuando el login es exitoso
        """
        self.root = root
        self.data_manager = data_manager
        self.config = config
        self.on_login_success = on_login_success
        self.concesionaria = data_manager.get_concesionaria()
        
        # Limpiar ventana principal
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Configurar ventana
        self.root.title(f"{self.config.app_name} - Login")
        self.root.geometry("400x500")
        self.root.configure(bg=self.config.get_color("background"))
        try:
            # Centrar si es Toplevel
            self.root.eval('tk::PlaceWindow . center')
        except Exception:
            pass
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg=self.config.get_color("background"))
        main_frame.pack(expand=True, fill="both", padx=40, pady=40)
        
        # Logo/título
        title_label = tk.Label(
            main_frame,
            text=self.config.app_name,
            font=self.config.get_font("title"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(pady=(0, 20))
        
        subtitle_label = tk.Label(
            main_frame,
            text="Sistema de Concesionaria",
            font=self.config.get_font("body"),
            fg=self.config.get_color("text_light"),
            bg=self.config.get_color("background")
        )
        subtitle_label.pack(pady=(0, 40))
        
        # Frame del formulario
        form_frame = tk.Frame(main_frame, bg=self.config.get_color("background"))
        form_frame.pack(fill="x")
        
        # ID de usuario
        tk.Label(
            form_frame,
            text="ID de Usuario:",
            font=self.config.get_font("body"),
            fg=self.config.get_color("text"),
            bg=self.config.get_color("background")
        ).pack(anchor="w", pady=(0, 5))
        
        self.id_entry = ttk.Entry(
            form_frame,
            font=self.config.get_font("body"),
            width=30
        )
        self.id_entry.pack(fill="x", pady=(0, 20))
        self.id_entry.focus()
        
        # Información de tipos de usuario
        info_frame = tk.Frame(form_frame, bg=self.config.get_color("gray_light"), relief="solid", bd=1)
        info_frame.pack(fill="x", pady=(0, 20))
        
        tk.Label(
            info_frame,
            text="Tipos de Usuario:",
            font=self.config.get_font("small"),
            fg=self.config.get_color("text"),
            bg=self.config.get_color("gray_light")
        ).pack(anchor="w", padx=10, pady=(10, 5))
        
        tk.Label(
            info_frame,
            text="• 1xxx - Cliente",
            font=self.config.get_font("small"),
            fg=self.config.get_color("text_light"),
            bg=self.config.get_color("gray_light")
        ).pack(anchor="w", padx=10)
        
        tk.Label(
            info_frame,
            text="• 2xxx - Empleado",
            font=self.config.get_font("small"),
            fg=self.config.get_color("text_light"),
            bg=self.config.get_color("gray_light")
        ).pack(anchor="w", padx=10)
        
        tk.Label(
            info_frame,
            text="• 3xxx - Administrador",
            font=self.config.get_font("small"),
            fg=self.config.get_color("text_light"),
            bg=self.config.get_color("gray_light")
        ).pack(anchor="w", padx=10, pady=(0, 10))
        
        # Botón de login
        login_button = tk.Button(
            form_frame,
            text="Iniciar Sesión",
            font=self.config.get_font("button"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("primary"),
            activebackground=self.config.get_color("secondary"),
            activeforeground=self.config.get_color("white"),
            relief="flat",
            padx=30,
            pady=10,
            command=self.login
        )
        login_button.pack(pady=20)
        
        # Botón de datos de ejemplo
        demo_button = tk.Button(
            form_frame,
            text="Ver Datos de Ejemplo",
            font=self.config.get_font("small"),
            fg=self.config.get_color("text_light"),
            bg=self.config.get_color("background"),
            activebackground=self.config.get_color("gray_light"),
            relief="flat",
            command=self.show_demo_data
        )
        demo_button.pack()
        
        # Bind Enter key
        self.root.bind('<Return>', lambda e: self.login())
    
    def login(self):
        """Procesa el login del usuario"""
        id_usuario = self.id_entry.get().strip()
        
        if not id_usuario:
            messagebox.showwarning("Error", "Por favor ingrese un ID de usuario")
            return
        
        # Autenticar usuario
        usuario = self.concesionaria.autenticar_usuario(id_usuario)
        
        if usuario:
            self.concesionaria.set_usuario_actual(usuario)
            
            # Mostrar mensaje de bienvenida
            tipo_usuario = usuario.get_tipo_usuario().title()
            messagebox.showinfo(
                "Bienvenido",
                f"¡Bienvenido {usuario.nombre_completo}!\nTipo de usuario: {tipo_usuario}"
            )
            
            # Llamar callback de éxito
            if self.on_login_success:
                self.on_login_success(usuario)
                # Si es Toplevel, cerrar solo el popup
                if isinstance(self.root, tk.Toplevel):
                    self.root.destroy()
            else:
                # Redirigir según tipo de usuario
                self.redirect_to_main_window(usuario)
        else:
            messagebox.showerror("Error", "ID de usuario no válido")
    
    def redirect_to_main_window(self, usuario):
        """Redirige a la ventana principal según el tipo de usuario"""
        from .main_window import MainWindow
        
        # Crear ventana principal
        main_window = MainWindow(self.root, self.data_manager, self.config)
        main_window.show()
    
    def show_demo_data(self):
        """Muestra los datos de ejemplo disponibles"""
        demo_info = """
Datos de Ejemplo Disponibles:

Clientes:
• 1001 - Juan Pérez
• 1002 - María González  
• 1003 - Carlos Rodríguez

Empleados:
• 2001 - Ana Martínez
• 2002 - Luis Fernández
• 2003 - Patricia Silva

Administradores:
• 3001 - Roberto Mendoza

Vehículos:
• Automóviles: Toyota Corolla, Honda Civic, Nissan Sentra
• Motocicletas: Yamaha YZF-R3, Honda CBR 600RR
• Camiones: Volvo FH16, Scania R500
        """
        
        messagebox.showinfo("Datos de Ejemplo", demo_info) 