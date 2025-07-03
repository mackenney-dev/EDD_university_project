"""
Núcleo principal de la aplicación ChileAutos - Versión ultra-modular
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# Importar configuración
from src.config import COLORS, FONTS, APP_CONFIG, SPACING
from src.auth.auth_manager import AuthManager
from src.data.csv_manager import CSVManager
from src.ui.auth_ui import AuthUI
from src.ui.vehicle_ui import VehicleUI
from src.ui.styles import setup_hover_styles

# Importar módulos de utilidades
from utils_app import buscar_vehiculos_hash, registrar_transaccion

# Importar módulos de administrador si están disponibles
try:
    from models.admin_modules import AdminModules
    ADMIN_MODULES_AVAILABLE = True
except ImportError:
    ADMIN_MODULES_AVAILABLE = False
    print("⚠️ admin_modules.py no está disponible.")

# Importar módulos de UI específicos
from ui_modules.landing_ui import LandingUI
from ui_modules.menu_ui import MenuUI
from ui_modules.dashboard_ui import DashboardUI


class ChileAutosApp(tk.Tk):
    """Aplicación principal ultra-modular de ChileAutos"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Configuración básica
        self.title(APP_CONFIG['title'])
        self.geometry(APP_CONFIG['geometry'])
        self.minsize(*APP_CONFIG['min_size'])
        self.configure(bg=COLORS['bg'])

        # Configurar estilos
        self.setup_styles()
        
        # Variables de estado
        self.current_user = None
        self.user_type = None
        
        # Inicializar managers
        self.auth_manager = AuthManager()
        self.csv_manager = CSVManager()
        
        # Inicializar UIs modulares
        self.auth_ui = AuthUI(self)
        self.vehicle_ui = VehicleUI(self)
        self.landing_ui = LandingUI(self)
        self.menu_ui = MenuUI(self)
        self.dashboard_ui = DashboardUI(self)
        
        # Configurar interfaz
        self.setup_interface()
        
        # Inicializar módulos de administrador
        if ADMIN_MODULES_AVAILABLE:
            self.admin_modules = AdminModules(self)
        else:
            self.admin_modules = None
        
        # Mostrar página de inicio
        self.landing_ui.show_landing_page()

    def setup_styles(self):
        """Configurar estilos básicos"""
        self.style = ttk.Style(self)
        self.style.theme_use('clam')
        
        # Configuración básica de estilos
        self.style.configure("TFrame", background=COLORS['bg'])
        self.style.configure("Card.TFrame", background=COLORS['card_bg'], relief="flat", borderwidth=1)
        self.style.configure("Header.TFrame", background=COLORS['header_bg'])
        
        # Configuración de etiquetas
        self.style.configure("Title.TLabel", font=FONTS['title'], background=COLORS['bg'], foreground=COLORS['text'])
        self.style.configure("Card.TLabel", font=FONTS['card_text'], background=COLORS['card_bg'], foreground=COLORS['text'])
        
        # Configuración de botones
        self.style.configure("Modern.TButton", font=FONTS['button'], padding=(SPACING['md'], SPACING['sm']))
        self.style.configure("Primary.TButton", font=FONTS['button_large'], padding=(SPACING['lg'], SPACING['md']))
        self.style.configure("Success.TButton", font=FONTS['button'], padding=(SPACING['md'], SPACING['sm']))
        
        # Configurar estilos hover
        setup_hover_styles(self.style)

    def setup_interface(self):
        """Configurar interfaz básica"""
        # Header
        self.header_frame = ttk.Frame(self, style="Header.TFrame", height=80)
        self.header_frame.pack(side="top", fill="x")
        self.header_frame.pack_propagate(False)
        
        # Contenido principal
        self.content_frame = ttk.Frame(self, style="TFrame")
        self.content_frame.pack(side="top", fill="both", expand=True, padx=SPACING['md'], pady=SPACING['md'])
        
        # Footer
        self.footer_frame = ttk.Frame(self, style="Header.TFrame", height=50)
        self.footer_frame.pack(side="bottom", fill="x")
        self.footer_frame.pack_propagate(False)
        
        # Construir componentes
        self._build_header()
        self._build_footer()
        
        # Frame para menú
        self.menu_frame = ttk.Frame(self.header_frame, style="Header.TFrame")
        self.menu_frame.pack(side="right", padx=SPACING['xl'], pady=SPACING['md'])

    def _build_header(self):
        """Construir header básico"""
        header_content = ttk.Frame(self.header_frame, style="Header.TFrame")
        header_content.pack(fill="both", expand=True, padx=SPACING['xl'], pady=SPACING['md'])
        
        # Logo
        logo_frame = ttk.Frame(header_content, style="Header.TFrame")
        logo_frame.pack(side="left")
        
        ttk.Label(logo_frame, text="🚗", font=(FONTS['family'], 32), 
                 background=COLORS['header_bg'], foreground="white").pack(side="left", padx=(0, SPACING['sm']))
        ttk.Label(logo_frame, text="ChileAutos", style="Title.TLabel").pack(side="left")
        
        # Botones de autenticación
        buttons_frame = ttk.Frame(header_content, style="Header.TFrame")
        buttons_frame.pack(side="right")
        
        self.btn_login = ttk.Button(buttons_frame, text="Iniciar Sesión", 
                                   style="Modern.TButton", 
                                   command=self.auth_ui.show_login_popup)
        self.btn_login.pack(side="right")
        
        self.btn_logout = ttk.Button(buttons_frame, text="Cerrar Sesión", 
                                    style="Modern.TButton", 
                                    command=self.logout)

    def _build_footer(self):
        """Construir footer básico"""
        footer_content = ttk.Frame(self.footer_frame, style="Header.TFrame")
        footer_content.pack(fill="both", expand=True, padx=SPACING['xl'])
        
        ttk.Label(footer_content, text="© 2024 ChileAutos - Concesionaria Premium", 
                 font=FONTS['small'], background=COLORS['header_bg'], 
                 foreground=COLORS['text_light']).pack(pady=SPACING['sm'])

    def clear_content(self):
        """Limpiar contenido actual"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        for widget in self.menu_frame.winfo_children():
            widget.destroy()

    def logout(self):
        """Cerrar sesión"""
        self.current_user = None
        self.user_type = None
        self.clear_content()
        
        # Actualizar botones
        self.btn_login.pack(side="right")
        self.btn_logout.pack_forget()
        
        # Volver a página principal
        self.landing_ui.show_landing_page()

    def show_menu(self, user_type):
        """Mostrar menú según tipo de usuario"""
        self.clear_content()
        
        if user_type == "administrador":
            self.dashboard_ui.show_admin_dashboard()
        else:
            self.menu_ui.show_user_menu(user_type)

    def handle_purchase(self, vehicle_id, vehicle_type, vehicle_data):
        """Manejar compra de vehículo"""
        if not self.current_user:
            response = messagebox.askyesno("Iniciar Sesión", 
                                         "Para realizar una compra, debes iniciar sesión.\n\n¿Deseas iniciar sesión ahora?")
            if response:
                self.auth_ui.show_login_popup()
            return
        
        response = messagebox.askyesno("Confirmar Compra", 
                                     f"¿Confirmar compra del vehículo?\n\n"
                                     f"🚗 {vehicle_data['Marca']} {vehicle_data['Modelo']}\n"
                                     f"💰 Precio: ${vehicle_data['Precio']:,.2f}\n"
                                     f"👤 Comprador: {self.current_user['nombre']} {self.current_user['apellido']}")
        
        if response:
            success = registrar_transaccion(self, vehicle_id, vehicle_type, 'compra')
            
            if success:
                messagebox.showinfo("Compra Exitosa", 
                                  f"✅ ¡Compra realizada con éxito!\n\n"
                                  f"🚗 {vehicle_data['Marca']} {vehicle_data['Modelo']}\n"
                                  f"💰 Precio: ${vehicle_data['Precio']:,.2f}\n"
                                  f"📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                
                # Actualizar vista
                self.landing_ui.show_all_vehicles()
            else:
                messagebox.showerror("Error", "Error al procesar la compra. Inténtalo de nuevo.")


def main():
    """Función principal"""
    app = ChileAutosApp()
    app.mainloop()


if __name__ == "__main__":
    main() 