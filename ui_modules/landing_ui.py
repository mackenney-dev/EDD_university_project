"""
Módulo para la página de inicio (Landing Page) - Versión modular
"""
import tkinter as tk
from tkinter import ttk, messagebox
from src.config import COLORS, FONTS, SPACING
from utils_app import buscar_vehiculos_hash, crear_filtros_avanzados, aplicar_filtros_avanzados
from src.utils.image_loader import cargar_imagen_vehiculo


class LandingUI:
    """Módulo para manejar la página de inicio"""
    
    def __init__(self, app):
        self.app = app

    def show_landing_page(self):
        """Mostrar página principal con catálogo global"""
        self.app.clear_content()

        # Contenedor principal
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True)

        # Botón volver al menú si hay usuario logueado
        def volver_menu():
            if self.app.user_type == "administrador":
                self.app.show_menu("administrador")
            elif self.app.user_type in ("cliente", "empleado"):
                self.app.show_menu(self.app.user_type)
        if self.app.current_user and self.app.user_type:
            ttk.Button(main_container, text="⬅️ Volver al Menú", style="Modern.TButton", command=volver_menu).pack(anchor="w", padx=SPACING['xl'], pady=(SPACING['md'], 0))

        # Header del catálogo
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(SPACING['xl'], SPACING['lg']))

        # Título principal
        hero_title = ttk.Label(header_frame, 
                              text="🚗 CATÁLOGO COMPLETO DE VEHÍCULOS", 
                              font=(FONTS['family'], 32, "bold"), 
                              foreground=COLORS['primary'],
                              background=COLORS['bg'],
                              justify="center")
        hero_title.pack(pady=(0, SPACING['sm']))

        # Subtítulo
        hero_subtitle = ttk.Label(header_frame, 
                                 text="Explora nuestra selección completa de automóviles, motocicletas y camiones\nBúsqueda avanzada • Filtros inteligentes • Compra segura", 
                                 font=FONTS['subtitle'],
                                 foreground=COLORS['text_light'],
                                 background=COLORS['bg'],
                                 justify="center")
        hero_subtitle.pack()

        # Sección de búsqueda y filtros
        search_section = ttk.Frame(main_container, style="TFrame")
        search_section.pack(fill="x", padx=SPACING['xxl'], pady=SPACING['lg'])

        # Tarjeta de búsqueda rápida
        quick_search_card = ttk.Frame(search_section, style="Card.TFrame", padding=SPACING['xl'])
        quick_search_card.pack(fill="x", pady=(0, SPACING['lg']))

        ttk.Label(quick_search_card, text="🔍 Búsqueda Rápida por Hash", 
                 style="Card.TLabel").pack(pady=(0, SPACING['lg']))

        # Campo de búsqueda rápida
        search_input_frame = ttk.Frame(quick_search_card, style="Card.TFrame")
        search_input_frame.pack(fill="x", pady=SPACING['sm'])

        ttk.Label(search_input_frame, text="Buscar por marca o modelo:", 
                 style="Card.TLabel").pack(side="left", padx=(0, SPACING['md']))

        self.var_search = tk.StringVar()
        search_entry = ttk.Entry(search_input_frame, 
                                textvariable=self.var_search, 
                                font=FONTS['normal'],
                                style="Modern.TEntry",
                                width=40)
        search_entry.pack(side="left", fill="x", expand=True, ipady=SPACING['sm'], padx=(0, SPACING['md']))

        btn_search = ttk.Button(search_input_frame, 
                               text="🔍 Buscar", 
                               style="Success.TButton", 
                               command=self.perform_global_search)
        btn_search.pack(side="right")

        btn_show_all = ttk.Button(search_input_frame, 
                                 text="📋 Ver Todos", 
                                 style="Primary.TButton", 
                                 command=self.show_all_vehicles)
        btn_show_all.pack(side="right", padx=(0, SPACING['sm']))

        # Sección de filtros avanzados
        filters_section = ttk.Frame(search_section, style="TFrame")
        filters_section.pack(fill="x", pady=SPACING['md'])

        # Selector de tipo de vehículo
        type_selector_frame = ttk.Frame(filters_section, style="Card.TFrame", padding=SPACING['lg'])
        type_selector_frame.pack(fill="x", pady=(0, SPACING['md']))

        ttk.Label(type_selector_frame, text="🎯 Selecciona el tipo de vehículo para filtros específicos:", 
                 style="Card.TLabel").pack(side="left", padx=(0, SPACING['md']))

        self.vehicle_type_var = tk.StringVar(value="todos")
        type_combo = ttk.Combobox(type_selector_frame, 
                                 textvariable=self.vehicle_type_var,
                                 values=["todos", "automoviles", "motocicletas", "camiones"],
                                 state="readonly",
                                 width=15)
        type_combo.pack(side="left", padx=(0, SPACING['md']))
        type_combo.bind('<<ComboboxSelected>>', self.on_vehicle_type_change)

        # Frame para filtros específicos
        self.filters_frame = ttk.Frame(filters_section, style="TFrame")
        self.filters_frame.pack(fill="x")

        # Sección de resultados
        results_section = ttk.Frame(main_container, style="TFrame")
        results_section.pack(fill="both", expand=True, padx=SPACING['xxl'], pady=SPACING['lg'])

        # Información de resultados
        self.lbl_results_info = ttk.Label(results_section, 
                                         text="💡 Usa la búsqueda rápida o los filtros para encontrar tu vehículo ideal", 
                                         style="Card.TLabel")
        self.lbl_results_info.pack(pady=(0, SPACING['md']))

        # Frame para mostrar vehículos
        self.vehicles_display_frame = ttk.Frame(results_section, style="TFrame")
        self.vehicles_display_frame.pack(fill="both", expand=True)

        # Mostrar todos los vehículos al inicio
        self.show_all_vehicles()

    def perform_global_search(self):
        """Búsqueda global usando hash"""
        term = self.var_search.get().strip()
        if not term:
            messagebox.showwarning("Advertencia", "Ingrese un término de búsqueda")
            return

        results = buscar_vehiculos_hash(self.app.csv_manager, term)
        self.display_global_results(results, f"Búsqueda: '{term}'")

    def show_all_vehicles(self):
        """Mostrar todos los vehículos disponibles"""
        results = buscar_vehiculos_hash(self.app.csv_manager, "")
        self.display_global_results(results, "Todos los vehículos disponibles")

    def on_vehicle_type_change(self, event=None):
        """Manejar cambio en el tipo de vehículo"""
        for widget in self.filters_frame.winfo_children():
            widget.destroy()
        
        vehicle_type = self.vehicle_type_var.get()
        
        if vehicle_type != "todos":
            self.filtros_vars = crear_filtros_avanzados(
                self.filters_frame, 
                vehicle_type, 
                self.apply_advanced_filters
            )
        else:
            ttk.Label(self.filters_frame, 
                     text="💡 Selecciona un tipo específico de vehículo para ver filtros avanzados", 
                     style="Card.TLabel",
                     font=FONTS['card_text']).pack(pady=SPACING['lg'])

    def apply_advanced_filters(self, filtros):
        """Aplicar filtros avanzados"""
        if not filtros:
            self.show_all_vehicles()
            return
        
        results = aplicar_filtros_avanzados(self.app.csv_manager, filtros)
        
        filter_desc = []
        for key, value in filtros.items():
            if key == 'año_desde':
                filter_desc.append(f"Año desde {value}")
            elif key == 'año_hasta':
                filter_desc.append(f"Año hasta {value}")
            elif key == 'precio_min':
                filter_desc.append(f"Precio desde ${value}")
            elif key == 'precio_max':
                filter_desc.append(f"Precio hasta ${value}")
            else:
                filter_desc.append(f"{key.title()}: {value}")
        
        filter_text = " | ".join(filter_desc)
        self.display_global_results(results, f"Filtros aplicados: {filter_text}")

    def display_global_results(self, results, title):
        """Mostrar resultados globales"""
        # Limpiar frame de resultados
        for widget in self.vehicles_display_frame.winfo_children():
            widget.destroy()
        
        # Actualizar información
        self.lbl_results_info.config(text=f"📊 {title} - {len(results)} vehículo(s) encontrado(s)")
        
        if not results:
            # Mostrar mensaje de no resultados
            no_results_frame = ttk.Frame(self.vehicles_display_frame, style="Card.TFrame", padding=SPACING['xl'])
            no_results_frame.pack(fill="x", pady=SPACING['lg'])
            
            ttk.Label(no_results_frame, text="🔍", 
                     font=(FONTS['family'], 48), 
                     background=COLORS['card_bg'],
                     foreground=COLORS['text_muted']).pack(pady=(0, SPACING['md']))
            ttk.Label(no_results_frame, text="No se encontraron vehículos", 
                     font=FONTS['card_title'],
                     foreground=COLORS['text'],
                     background=COLORS['card_bg']).pack(pady=(0, SPACING['sm']))
            ttk.Label(no_results_frame, text="Intenta con otros términos de búsqueda o filtros", 
                     font=FONTS['card_text'],
                     foreground=COLORS['text_muted'],
                     background=COLORS['card_bg']).pack()
            return
        
        # Crear contenedor con scroll
        canvas = tk.Canvas(self.vehicles_display_frame, 
                          background=COLORS['bg'], 
                          highlightthickness=0,
                          borderwidth=0)
        scrollbar = ttk.Scrollbar(self.vehicles_display_frame, orient="vertical", command=canvas.yview)
        results_inner_frame = ttk.Frame(canvas, style="TFrame")

        results_inner_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=results_inner_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mostrar vehículos en grid
        row = 0
        col = 0
        max_cols = 3
        
        for vehicle_data, vehicle_type in results:
            card = self.create_global_vehicle_card(results_inner_frame, vehicle_data, vehicle_type)
            card.grid(row=row, column=col, padx=SPACING['sm'], pady=SPACING['sm'], sticky="nsew")
            
            col += 1
            if col >= max_cols:
                col = 0
                row += 1
        
        # Configurar grid responsive
        for i in range(max_cols):
            results_inner_frame.columnconfigure(i, weight=1)

        # Configurar scroll con mouse wheel
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        canvas.bind("<MouseWheel>", _on_mousewheel)

    def create_global_vehicle_card(self, parent, vehicle_data, vehicle_type):
        """Crear tarjeta de vehículo para la vista global"""
        # Crear frame de la tarjeta
        card = ttk.Frame(parent, style="Card.TFrame", padding=SPACING['lg'])
        
        # Icono según tipo de vehículo
        vehicle_icons = {
            'automoviles': '🚗',
            'motocicletas': '🏍️',
            'camiones': '🚛'
        }
        icon = vehicle_icons.get(vehicle_type, '🚗')
        
        # Header de la tarjeta
        header_frame = ttk.Frame(card, style="Card.TFrame")
        header_frame.pack(fill="x", pady=(0, SPACING['md']))
        
        ttk.Label(header_frame, text=icon, 
                 font=(FONTS['family'], 24), 
                 background=COLORS['card_bg']).pack(side="left")
        
        type_label = ttk.Label(header_frame, text=vehicle_type.title(), 
                              font=FONTS['small'],
                              foreground=COLORS['text_light'],
                              background=COLORS['card_bg'])
        type_label.pack(side="right")
        
        # Cargar imagen del vehículo
        try:
            imagen = cargar_imagen_vehiculo(vehicle_data['Marca'], vehicle_data['Modelo'])
            if imagen:
                img_frame = ttk.Frame(card, style="Card.TFrame")
                img_frame.pack(fill="x", pady=(0, SPACING['md']))
                
                img_label = ttk.Label(img_frame, image=imagen, background=COLORS['card_bg'])
                img_label.image = imagen  # Mantener referencia
                img_label.pack()
        except Exception as e:
            print(f"Error cargando imagen para {vehicle_data['Marca']} {vehicle_data['Modelo']}: {e}")
        
        # Información del vehículo
        info_frame = ttk.Frame(card, style="Card.TFrame")
        info_frame.pack(fill="x", pady=(0, SPACING['lg']))
        
        # Marca y modelo
        ttk.Label(info_frame, text=f"{vehicle_data['Marca']} {vehicle_data['Modelo']}", 
                 font=FONTS['card_title'],
                 foreground=COLORS['primary'],
                 background=COLORS['card_bg']).pack(anchor="w", pady=(0, SPACING['xs']))
        
        # Detalles
        details_text = f"Año: {vehicle_data['Año']} | Color: {vehicle_data['Color']}"
        ttk.Label(info_frame, text=details_text, 
                 font=FONTS['small'],
                 foreground=COLORS['text_light'],
                 background=COLORS['card_bg']).pack(anchor="w", pady=(0, SPACING['xs']))
        
        # Detalles específicos por tipo
        if vehicle_type == 'automoviles' and 'Combustible' in vehicle_data:
            ttk.Label(info_frame, text=f"Combustible: {vehicle_data['Combustible']}", 
                     font=FONTS['small'],
                     foreground=COLORS['text_light'],
                     background=COLORS['card_bg']).pack(anchor="w", pady=(0, SPACING['xs']))
        elif vehicle_type == 'motocicletas' and 'Cilindrada' in vehicle_data:
            ttk.Label(info_frame, text=f"Cilindrada: {vehicle_data['Cilindrada']}cc", 
                     font=FONTS['small'],
                     foreground=COLORS['text_light'],
                     background=COLORS['card_bg']).pack(anchor="w", pady=(0, SPACING['xs']))
        elif vehicle_type == 'camiones' and 'Carga_kg' in vehicle_data:
            ttk.Label(info_frame, text=f"Carga: {vehicle_data['Carga_kg']}kg", 
                     font=FONTS['small'],
                     foreground=COLORS['text_light'],
                     background=COLORS['card_bg']).pack(anchor="w", pady=(0, SPACING['xs']))
        
        # Precio
        price_frame = ttk.Frame(card, style="Card.TFrame")
        price_frame.pack(fill="x", pady=(0, SPACING['md']))
        
        ttk.Label(price_frame, text=f"${vehicle_data['Precio']:,.2f}", 
                 font=FONTS['large'],
                 foreground=COLORS['success'],
                 background=COLORS['card_bg']).pack(side="left")
        
        # Botón de compra
        btn_comprar = ttk.Button(card, text="🛒 Comprar", 
                                style="Success.TButton",
                                command=lambda: self.app.handle_purchase(vehicle_data['ID'], vehicle_type, vehicle_data))
        btn_comprar.pack(fill="x")
        
        return card 