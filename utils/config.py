"""
Configuración global de la aplicación ChileAutos
"""

class Config:
    """Clase de configuración para la aplicación"""
    
    def __init__(self):
        """Inicializa la configuración"""
        # Colores de la aplicación
        self.colors = {
            "background": "#f0f0f0",
            "primary": "#2c3e50",
            "secondary": "#3498db",
            "accent": "#e74c3c",
            "success": "#27ae60",
            "warning": "#f39c12",
            "text": "#2c3e50",
            "text_light": "#7f8c8d",
            "white": "#ffffff",
            "gray_light": "#ecf0f1",
            "gray": "#bdc3c7"
        }
        
        # Estilos de fuentes
        self.fonts = {
            "title": ("Arial", 16, "bold"),
            "subtitle": ("Arial", 14, "bold"),
            "body": ("Arial", 12),
            "small": ("Arial", 10),
            "button": ("Arial", 11, "bold")
        }
        
        # Configuración de archivos
        self.data_files = {
            "vehicles": "data/vehicles.csv",
            "users": "data/users.csv",
            "transactions": "data/transactions.csv"
        }
        
        # Configuración de imágenes
        self.image_path = "assets/images/"
        
        # Configuración de la aplicación
        self.app_name = "ChileAutos"
        self.version = "1.0.0"
        
    def get_color(self, color_name):
        """Obtiene un color por nombre"""
        return self.colors.get(color_name, "#000000")
    
    def get_font(self, font_name):
        """Obtiene una fuente por nombre"""
        return self.fonts.get(font_name, ("Arial", 12))
    
    def get_data_file(self, file_name):
        """Obtiene la ruta de un archivo de datos"""
        return self.data_files.get(file_name, "") 