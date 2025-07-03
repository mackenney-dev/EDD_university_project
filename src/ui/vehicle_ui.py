"""
Componentes de interfaz de usuario para vehículos - Versión moderna
"""
import tkinter as tk
from tkinter import ttk, messagebox
from src.config import FONTS, COLORS, CATALOG_TITLES, SPACING, SIZES
from src.utils.image_loader import cargar_imagen_vehiculo


class VehicleUI:
    """Clase para manejar la interfaz de usuario de vehículos"""
    
    def __init__(self, app):
        self.app = app
        self.font_family = FONTS['family']
        self.primary_color = COLORS['primary']
        self.accent_color = COLORS['accent']
        self.bg_color = COLORS['bg']
        self.text_color = COLORS['text']
        self.gray_text = COLORS['text_light']

    def show_vehicle_type_selection(self):
        """Mostrar ventana de selección de tipo de vehículo"""
        selection_window = tk.Toplevel(self.app)
        selection_window.title("Seleccionar Tipo de Vehículo")
        selection_window.geometry("400x300")
        selection_window.configure(bg=self.bg_color)
        selection_window.transient(self.app)
        selection_window.grab_set()

        # Centrar la ventana
        selection_window.geometry("+{}+{}".format(
            int(self.app.winfo_x() + self.app.winfo_width()/2 - 200),
            int(self.app.winfo_y() + self.app.winfo_height()/2 - 150)
        ))

        title_lbl = ttk.Label(selection_window, text="¿Qué tipo de vehículo buscas?", 
                             font=(self.font_family, 18, "bold"))
        title_lbl.pack(pady=30)

        # Botones para cada tipo de vehículo
        btn_autos = ttk.Button(selection_window, text="🚗 Automóviles", style="Button.TButton",
                              command=lambda: [selection_window.destroy(), 
                                             self.app.show_vehicle_catalog('automoviles')])
        btn_autos.pack(fill="x", padx=50, pady=10)

        btn_motos = ttk.Button(selection_window, text="🏍️ Motocicletas", style="Button.TButton",
                              command=lambda: [selection_window.destroy(), 
                                             self.app.show_vehicle_catalog('motocicletas')])
        btn_motos.pack(fill="x", padx=50, pady=10)

        btn_camiones = ttk.Button(selection_window, text="🚛 Camiones", style="Button.TButton",
                                 command=lambda: [selection_window.destroy(), 
                                                self.app.show_vehicle_catalog('camiones')])
        btn_camiones.pack(fill="x", padx=50, pady=10)

        btn_cancel = ttk.Button(selection_window, text="Cancelar", style="Button.TButton",
                               command=selection_window.destroy)
        btn_cancel.pack(fill="x", padx=50, pady=20)

    def show_vehicle_catalog(self, vehicle_type):
        """Mostrar catálogo específico de vehículos con filtros"""
        self.app.clear_content()
        
        # Cargar datos del CSV
        df = self.app.csv_manager.load_vehicles_from_csv(vehicle_type)
        
        # Contenedor principal
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con título y botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.app.show_landing_page)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text=CATALOG_TITLES[vehicle_type], 
                             font=(self.font_family, 24, "bold"), foreground=self.text_color)
        title_lbl.pack(side="left", padx=(20, 0))

        # Panel de filtros
        filter_frame = ttk.LabelFrame(main_container, text="Filtros", padding=15)
        filter_frame.pack(fill="x", pady=(0, 20))

        self.create_filter_interface(filter_frame, vehicle_type, df)

        # Área de resultados
        results_frame = ttk.Frame(main_container, style="TFrame")
        results_frame.pack(fill="both", expand=True)

        # Crear área desplazable para resultados
        canvas = tk.Canvas(results_frame, background=self.bg_color, highlightthickness=0)
        scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=canvas.yview)
        self.app.catalog_inner_frame = ttk.Frame(canvas, style="TFrame")

        self.app.catalog_inner_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=self.app.catalog_inner_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mostrar todos los vehículos inicialmente
        self.display_vehicles(df, vehicle_type)

    def create_filter_interface(self, parent, vehicle_type, df):
        """Crear interfaz de filtros específica para cada tipo de vehículo"""
        # Filtros comunes
        common_frame = ttk.Frame(parent, style="TFrame")
        common_frame.pack(fill="x", pady=(0, 10))

        # Filtro por marca
        ttk.Label(common_frame, text="Marca:").grid(row=0, column=0, padx=(0, 5), sticky="w")
        self.app.marca_var = tk.StringVar(value="Todas")
        marcas = ["Todas"] + sorted(df['Marca'].unique().tolist())
        marca_combo = ttk.Combobox(common_frame, textvariable=self.app.marca_var, values=marcas, 
                                  state="readonly", width=15)
        marca_combo.grid(row=0, column=1, padx=(0, 15))

        # Filtro por año
        ttk.Label(common_frame, text="Año desde:").grid(row=0, column=2, padx=(0, 5), sticky="w")
        self.app.año_desde_var = tk.StringVar(value="Todos")
        años = ["Todos"] + sorted([str(año) for año in df['Año'].unique()], reverse=True)
        año_combo = ttk.Combobox(common_frame, textvariable=self.app.año_desde_var, values=años, 
                                state="readonly", width=10)
        año_combo.grid(row=0, column=3, padx=(0, 15))

        # Filtro por precio máximo
        ttk.Label(common_frame, text="Precio máx:").grid(row=0, column=4, padx=(0, 5), sticky="w")
        self.app.precio_max_var = tk.StringVar()
        precio_entry = ttk.Entry(common_frame, textvariable=self.app.precio_max_var, width=12)
        precio_entry.grid(row=0, column=5, padx=(0, 15))

        # Filtros específicos según el tipo de vehículo
        specific_frame = ttk.Frame(parent, style="TFrame")
        specific_frame.pack(fill="x", pady=(10, 0))

        if vehicle_type == 'automoviles':
            # Filtro por combustible
            ttk.Label(specific_frame, text="Combustible:").grid(row=0, column=0, padx=(0, 5), sticky="w")
            self.app.combustible_var = tk.StringVar(value="Todos")
            combustibles = ["Todos"] + sorted(df['Combustible'].unique().tolist())
            combustible_combo = ttk.Combobox(specific_frame, textvariable=self.app.combustible_var, 
                                           values=combustibles, state="readonly", width=15)
            combustible_combo.grid(row=0, column=1, padx=(0, 15))

        elif vehicle_type == 'motocicletas':
            # Filtro por cilindrada
            ttk.Label(specific_frame, text="Cilindrada mín:").grid(row=0, column=0, padx=(0, 5), sticky="w")
            self.app.cilindrada_min_var = tk.StringVar()
            cilindrada_entry = ttk.Entry(specific_frame, textvariable=self.app.cilindrada_min_var, width=12)
            cilindrada_entry.grid(row=0, column=1, padx=(0, 15))

        elif vehicle_type == 'camiones':
            # Filtro por capacidad de carga
            ttk.Label(specific_frame, text="Carga mín (kg):").grid(row=0, column=0, padx=(0, 5), sticky="w")
            self.app.carga_min_var = tk.StringVar()
            carga_entry = ttk.Entry(specific_frame, textvariable=self.app.carga_min_var, width=12)
            carga_entry.grid(row=0, column=1, padx=(0, 15))

        # Botón de aplicar filtros
        btn_filter = ttk.Button(parent, text="Aplicar Filtros", style="Button.TButton",
                               command=lambda: self.app.apply_filters(vehicle_type))
        btn_filter.pack(pady=(15, 0))

        # Guardar referencia del DataFrame original para filtros
        self.app.original_df = df.copy()
        self.app.current_vehicle_type = vehicle_type

    def display_vehicles(self, df, vehicle_type):
        """Mostrar vehículos en formato de tarjetas"""
        # Limpiar resultados anteriores
        for widget in self.app.catalog_inner_frame.winfo_children():
            widget.destroy()

        if df.empty:
            no_results_lbl = ttk.Label(self.app.catalog_inner_frame, 
                                      text="No se encontraron vehículos con los filtros aplicados.",
                                      font=(self.font_family, 16), foreground=self.gray_text)
            no_results_lbl.pack(pady=50)
            return

        # Mostrar cantidad de resultados
        count_lbl = ttk.Label(self.app.catalog_inner_frame, 
                             text=f"Encontrados: {len(df)} vehículo(s)",
                             font=(self.font_family, 14, "bold"), foreground=self.text_color)
        count_lbl.pack(pady=(0, 20))

        # Mostrar tarjetas de vehículos en grid
        cards_frame = ttk.Frame(self.app.catalog_inner_frame, style="TFrame")
        cards_frame.pack(fill="both", expand=True)

        max_cols = 3
        row = 0
        col = 0
        padding = 15

        for index, vehicle in df.iterrows():
            card = self.create_vehicle_card(cards_frame, vehicle, vehicle_type)
            card.grid(row=row, column=col, padx=padding, pady=padding, sticky="nsew")

            col += 1
            if col >= max_cols:
                col = 0
                row += 1

        # Configurar peso de columnas para distribución uniforme
        for c in range(max_cols):
            cards_frame.columnconfigure(c, weight=1)

    def create_vehicle_card(self, parent, vehicle, vehicle_type):
        """Crear una tarjeta individual de vehículo"""
        card = ttk.Frame(parent, style="TFrame", padding=15, relief="raised", borderwidth=2)

        # Cargar imagen del vehículo
        vehicle_image = cargar_imagen_vehiculo(vehicle['Marca'], vehicle['Modelo'])
        
        if vehicle_image:
            # Mostrar imagen real del vehículo
            img_label = tk.Label(card, image=vehicle_image, bg="white", relief="ridge", bd=2)
            # Guardar referencia para evitar que el recolector de basura elimine la imagen
            setattr(img_label, "_image_keep", vehicle_image)
            img_label.pack(fill="x", pady=(0, 10))
        else:
            # Imagen placeholder del vehículo si no se encuentra la imagen
            img_placeholder = tk.Label(card, width=25, height=8, bg="#e0f7fa", fg=self.primary_color,
                                      text=f"{vehicle['Marca']}\n{vehicle['Modelo']}",
                                      font=(self.font_family, 12, "bold"),
                                      relief="ridge", bd=2, justify="center")
            img_placeholder.pack(fill="x", pady=(0, 10))

        # Título del vehículo
        title_lbl = ttk.Label(card, text=f"{vehicle['Marca']} {vehicle['Modelo']}",
                             font=(self.font_family, 16, "bold"), foreground=self.text_color)
        title_lbl.pack(pady=(0, 8))

        # Detalles básicos
        details = f"Año: {vehicle['Año']} | Color: {vehicle['Color']}"
        ttk.Label(card, text=details, font=(self.font_family, 11), 
                 foreground=self.gray_text).pack()

        # Detalles específicos según tipo
        specific_details = "Sin detalles específicos"
        if vehicle_type == 'automoviles':
            specific_details = f"Puertas: {vehicle['Puertas']} | Combustible: {vehicle['Combustible']}"
        elif vehicle_type == 'motocicletas':
            specific_details = f"Cilindrada: {vehicle['Cilindrada']}cc | Manubrio: {vehicle['Manubrio']}"
        elif vehicle_type == 'camiones':
            specific_details = f"Carga: {vehicle['Carga_kg']}kg | Ejes: {vehicle['Ejes']}"

        ttk.Label(card, text=specific_details, font=(self.font_family, 10), 
                 foreground=self.gray_text).pack(pady=(4, 8))

        # Precio
        price_text = f"Precio: ${vehicle['Precio']:,.2f}"
        ttk.Label(card, text=price_text, font=(self.font_family, 14, "bold"), 
                 foreground=self.accent_color).pack(pady=(0, 12))

        # Botones de acción
        btn_frame = ttk.Frame(card, style="TFrame")
        btn_frame.pack(fill="x")

        # Botones diferentes según el tipo de usuario
        if self.app.user_type == "cliente":
            # Cliente puede comprar y solicitar prueba
            btn_test_drive = ttk.Button(btn_frame, text="🚗 Solicitar Prueba", style="Button.TButton",
                                       command=lambda v_id=vehicle['ID']: self.app.solicitar_prueba(v_id))
            btn_test_drive.pack(fill="x", pady=(0, 8))

            btn_purchase = ttk.Button(btn_frame, text="💰 Comprar Vehículo", style="Button.TButton",
                                     command=lambda v_id=vehicle['ID']: self.app.comprar_vehiculo(v_id))
            btn_purchase.pack(fill="x")
        elif self.app.user_type == "empleado":
            # Empleado puede vender
            btn_sell = ttk.Button(btn_frame, text="🤝 Vender Vehículo", style="Button.TButton",
                                 command=lambda v_id=vehicle['ID']: self.app.vender_vehiculo(v_id))
            btn_sell.pack(fill="x")
        else:
            # Visitante sin login solo puede solicitar prueba
            btn_test_drive = ttk.Button(btn_frame, text="🚗 Solicitar Prueba", style="Button.TButton",
                                       command=lambda v_id=vehicle['ID']: self.app.solicitar_prueba(v_id))
            btn_test_drive.pack(fill="x")

        return card
