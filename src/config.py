"""
Configuración general de la aplicación ChileAutos
"""

# Configuración de colores y estilos - Diseño moderno y atractivo
COLORS = {
    'primary': "#1e3a8a",      # Azul marino profundo
    'accent': "#3b82f6",       # Azul brillante
    'secondary': "#6366f1",    # Índigo
    'success': "#10b981",      # Verde esmeralda
    'warning': "#f59e0b",      # Ámbar
    'danger': "#ef4444",       # Rojo coral
    'error': "#ef4444",        # Rojo para errores
    'bg': "#f8fafc",          # Gris muy claro
    'card_bg': "#ffffff",      # Blanco puro para tarjetas
    'text': "#1f2937",        # Gris muy oscuro
    'text_light': "#6b7280",  # Gris medio
    'text_muted': "#9ca3af",  # Gris claro
    'header_bg': "#1e3a8a",   # Azul marino
    'footer_bg': "#f1f5f9",   # Gris muy claro
    'border': "#e5e7eb",      # Gris borde
    'hover': "#dbeafe",       # Azul muy claro para hover
    'gradient_start': "#1e3a8a",
    'gradient_end': "#3b82f6"
}

# Configuración de fuentes mejoradas
FONTS = {
    'family': "Segoe UI",
    'family_alt': "Arial",
    'title': ("Segoe UI", 24, "bold"),
    'subtitle': ("Segoe UI", 16, "normal"),
    'header': ("Segoe UI", 28, "bold"),
    'button': ("Segoe UI", 11, "bold"),
    'button_large': ("Segoe UI", 13, "bold"),
    'card_title': ("Segoe UI", 18, "bold"),
    'card_text': ("Segoe UI", 12, "normal"),
    'small': ("Segoe UI", 10, "normal"),
    'large': ("Segoe UI", 20, "bold"),
    'normal': ("Segoe UI", 12)
}

# Configuración de espaciado y dimensiones
SPACING = {
    'xs': 4,
    'sm': 8,
    'md': 16,
    'lg': 24,
    'xl': 32,
    'xxl': 48
}

SIZES = {
    'button_height': 45,
    'input_height': 40,
    'card_padding': 20,
    'border_radius': 8,
    'shadow_offset': 2
}

# Configuración de archivos CSV
CSV_FILES = {
    'automoviles': 'automoviles.csv',
    'motocicletas': 'motocicletas.csv', 
    'camiones': 'camiones.csv',
    'clientes_auth': 'clientes_auth.csv',
    'empleados_auth': 'empleados_auth.csv',
    'administradores_auth': 'administradores_auth.csv', 
    'transacciones': 'transacciones.csv'
}

# Configuración de la aplicación
APP_CONFIG = {
    'title': "ChileAutos - Concesionaria Premium",
    'geometry': "1400x900",
    'min_size': (800, 600),  # Reducido para mejor compatibilidad
    'icon_font': "🚗"
}

# Configuración responsive
RESPONSIVE = {
    'breakpoints': {
        'sm': 800,   # Pantallas pequeñas
        'md': 1024,  # Pantallas medianas
        'lg': 1200,  # Pantallas grandes
        'xl': 1400   # Pantallas extra grandes
    },
    'grid_columns': {
        'sm': 1,     # 1 columna en pantallas pequeñas
        'md': 2,     # 2 columnas en pantallas medianas
        'lg': 3,     # 3 columnas en pantallas grandes
        'xl': 4      # 4 columnas en pantallas extra grandes
    },
    'card_widths': {
        'sm': 280,   # Ancho mínimo para tarjetas
        'md': 320,   # Ancho medio
        'lg': 360,   # Ancho grande
        'xl': 400    # Ancho máximo
    },
    'font_scaling': {
        'sm': 0.8,   # Escala de fuente para pantallas pequeñas
        'md': 0.9,   # Escala media
        'lg': 1.0,   # Escala normal
        'xl': 1.1    # Escala grande
    }
}

# Mapeo de imágenes de vehículos
IMAGE_MAPPING = {
    # Automóviles
    'corolla': 'corolla.png',
    'civic': 'civicnegro.png', 
    'focus': 'focusgris.png',
    'cruze': 'cruzerojo.png',
    'sentra': 'sentraazul.png',
    'elantra': 'elantra.png',
    'hilux': 'honda.png',  # Usar imagen por defecto para Hilux
    
    # Motocicletas  
    'mt-07': 'yamaha.png',
    'mt07': 'yamaha.png',
    'cbr600rr': 'honda.png',
    'ninja 300': 'ninja.png',
    'ninja300': 'ninja.png',
    'gsx-r750': 'suzuki.png',
    'gsxr750': 'suzuki.png',
    
    # Camiones
    'fh': 'volvo.png',
    'actros': 'mercedez.png',
    'r-series': 'scania.png',
    'rseries': 'scania.png',
    
    # Por marca
    'toyota': 'corolla.png',
    'yamaha': 'yamaha.png',
    'honda': 'honda.png', 
    'kawasaki': 'ninja.png',
    'suzuki': 'suzuki.png',
    'volvo': 'volvo.png',
    'mercedes-benz': 'mercedez.png',
    'scania': 'scania.png',
    'ford': 'focusgris.png',
    'chevrolet': 'cruzerojo.png',
    'nissan': 'sentraazul.png',
    'hyundai': 'elantra.png'
}

# Títulos de catálogos
CATALOG_TITLES = {
    'automoviles': 'Catálogo de Automóviles',
    'motocicletas': 'Catálogo de Motocicletas', 
    'camiones': 'Catálogo de Camiones'
}
