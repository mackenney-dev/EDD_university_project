"""
Estilos adicionales y efectos visuales para la aplicación
"""
import tkinter as tk
from tkinter import ttk
from ..config import COLORS, FONTS, SPACING, SIZES


class ModernStyles:
    """Clase para manejar estilos modernos y efectos visuales"""
    
    @staticmethod
    def create_gradient_frame(parent, color1, color2, height=100):
        """Crear un frame con efecto degradado simulado"""
        frame = tk.Frame(parent, height=height)
        frame.pack_propagate(False)
        
        # Simular degradado con múltiples frames
        steps = 20
        for i in range(steps):
            # Interpolación de colores
            ratio = i / steps
            r1, g1, b1 = ModernStyles.hex_to_rgb(color1)
            r2, g2, b2 = ModernStyles.hex_to_rgb(color2)
            
            r = int(r1 + (r2 - r1) * ratio)
            g = int(g1 + (g2 - g1) * ratio)
            b = int(b1 + (b2 - b1) * ratio)
            
            color = f"#{r:02x}{g:02x}{b:02x}"
            
            step_frame = tk.Frame(frame, bg=color, height=height//steps)
            step_frame.pack(fill="x")
            
        return frame
    
    @staticmethod
    def hex_to_rgb(hex_color):
        """Convertir color hexadecimal a RGB"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    @staticmethod
    def create_card_with_shadow(parent, padding=20, shadow_color="#e0e0e0"):
        """Crear una tarjeta con efecto de sombra"""
        # Frame contenedor para la sombra
        shadow_frame = tk.Frame(parent, bg=shadow_color, height=2)
        shadow_frame.pack(fill="x", padx=(2, 0), pady=(2, 0))
        
        # Frame principal de la tarjeta
        card_frame = ttk.Frame(parent, style="Card.TFrame", padding=padding)
        card_frame.pack(fill="x", padx=(0, 2), pady=(0, 2))
        
        return card_frame
    
    @staticmethod
    def create_hover_button(parent, text, command, style="Modern.TButton"):
        """Crear un botón con efectos hover"""
        def on_enter(event):
            event.widget.configure(style="Hover.TButton")
        
        def on_leave(event):
            event.widget.configure(style=style)
        
        button = ttk.Button(parent, text=text, command=command, style=style)
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        
        return button
    
    @staticmethod
    def create_animated_separator(parent, color=COLORS['border'], width=2):
        """Crear un separador animado"""
        canvas = tk.Canvas(parent, height=width, bg=COLORS['bg'], highlightthickness=0)
        canvas.pack(fill="x", pady=SPACING['sm'])
        
        # Línea animada (simulada con color sólido por simplicidad)
        canvas.create_line(0, width//2, 400, width//2, fill=color, width=width)
        
        return canvas
    
    @staticmethod
    def create_icon_button(parent, icon, text, command, icon_size=24):
        """Crear un botón con icono grande"""
        button_frame = ttk.Frame(parent, style="Card.TFrame", padding=SPACING['lg'])
        
        # Icono
        icon_label = tk.Label(button_frame, 
                             text=icon, 
                             font=(FONTS['family'], icon_size),
                             bg=COLORS['card_bg'],
                             fg=COLORS['primary'])
        icon_label.pack(pady=(0, SPACING['sm']))
        
        # Texto
        text_label = tk.Label(button_frame,
                             text=text,
                             font=FONTS['button_large'],
                             bg=COLORS['card_bg'],
                             fg=COLORS['text'])
        text_label.pack(pady=(0, SPACING['md']))
        
        # Botón
        action_button = ttk.Button(button_frame, 
                                  text="Acceder", 
                                  command=command,
                                  style="Primary.TButton")
        action_button.pack(fill="x")
        
        # Efecto hover para toda la tarjeta
        def on_card_enter(event):
            button_frame.configure(style="Hover.TFrame")
        
        def on_card_leave(event):
            button_frame.configure(style="Card.TFrame")
        
        button_frame.bind("<Enter>", on_card_enter)
        button_frame.bind("<Leave>", on_card_leave)
        
        return button_frame
    
    @staticmethod
    def create_responsive_grid(parent, widgets, max_cols=3, equal_width=True):
        """Crear un grid responsive que se adapta al tamaño de la ventana"""
        grid_frame = ttk.Frame(parent, style="TFrame")
        
        def update_grid(*args):
            # Obtener ancho actual
            parent.update_idletasks()
            width = parent.winfo_width()
            
            # Calcular número de columnas basado en el ancho
            if width < 800:
                cols = 1
            elif width < 1200:
                cols = 2
            else:
                cols = min(max_cols, len(widgets))
            
            # Limpiar grid actual
            for widget in grid_frame.winfo_children():
                widget.grid_forget()
            
            # Reorganizar widgets
            for i, widget in enumerate(widgets):
                row = i // cols
                col = i % cols
                widget.grid(row=row, column=col, 
                           padx=SPACING['sm'], pady=SPACING['sm'],
                           sticky="nsew" if equal_width else "n")
            
            # Configurar pesos de columnas
            for i in range(cols):
                grid_frame.columnconfigure(i, weight=1)
        
        # Bind para redimensionar
        parent.bind("<Configure>", update_grid)
        update_grid()  # Configuración inicial
        
        return grid_frame


class ResponsiveLayout:
    """Clase para manejar diseños responsive"""
    
    @staticmethod
    def create_responsive_frame(parent, breakpoints=None):
        """Crear un frame que se adapta a diferentes tamaños de pantalla"""
        if breakpoints is None:
            breakpoints = {
                'mobile': 600,
                'tablet': 900,
                'desktop': 1200
            }
        
        frame = ttk.Frame(parent, style="TFrame")
        frame.breakpoints = breakpoints
        frame.current_layout = 'desktop'
        
        def update_layout(*args):
            parent.update_idletasks()
            width = parent.winfo_width()
            
            new_layout = 'desktop'
            if width <= breakpoints['mobile']:
                new_layout = 'mobile'
            elif width <= breakpoints['tablet']:
                new_layout = 'tablet'
            
            if new_layout != frame.current_layout:
                frame.current_layout = new_layout
                frame.event_generate("<<LayoutChanged>>")
        
        parent.bind("<Configure>", update_layout)
        
        return frame
    
    @staticmethod
    def get_responsive_padding(layout_type):
        """Obtener padding responsive basado en el tipo de layout"""
        padding_map = {
            'mobile': SPACING['sm'],
            'tablet': SPACING['md'],
            'desktop': SPACING['xl']
        }
        return padding_map.get(layout_type, SPACING['md'])
    
    @staticmethod
    def get_responsive_font(layout_type, base_font):
        """Obtener tamaño de fuente responsive"""
        scale_map = {
            'mobile': 0.8,
            'tablet': 0.9,
            'desktop': 1.0
        }
        scale = scale_map.get(layout_type, 1.0)
        
        family, size, *style = base_font
        new_size = int(size * scale)
        return (family, new_size, *style)


# Configuración de estilos hover adicionales
def setup_hover_styles(style_obj):
    """Configurar estilos adicionales para efectos hover"""
    # Estilo hover para botones
    style_obj.configure("Hover.TButton",
                       font=FONTS['button'],
                       padding=(SPACING['md'], SPACING['sm']),
                       foreground="white",
                       background=COLORS['secondary'],
                       borderwidth=0,
                       focuscolor="none")
    
    # Estilo hover para frames
    style_obj.configure("Hover.TFrame",
                       background=COLORS['hover'],
                       relief="raised",
                       borderwidth=1)
    
    # Estilo para tarjetas elevadas
    style_obj.configure("Elevated.TFrame",
                       background=COLORS['card_bg'],
                       relief="raised",
                       borderwidth=2)
