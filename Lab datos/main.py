import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import os
import hashlib
from datetime import datetime
try:
    import matplotlib
    matplotlib.use('TkAgg')  # Usar backend de Tkinter
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    import matplotlib.dates as mdates
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("⚠️ Matplotlib no está disponible. Los gráficos del dashboard no funcionarán.")

from models.cliente import Cliente
from models.empleado import Empleado
from models.automovil import Automovil
from models.motocicleta import Motocicleta
from models.camion import Camion

# Importar módulos de administrador si están disponibles
try:
    from models.admin_modules import AdminModules
    ADMIN_MODULES_AVAILABLE = True
except ImportError:
    ADMIN_MODULES_AVAILABLE = False
    print("⚠️ admin_modules.py no está disponible. Funcionalidades de administrador limitadas.")


class ChileAutosApp(tk.Tk):
    def __init__(self, inventario, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.title("JRSMB - Concesionaria")
        self.geometry("1200x750")
        self.minsize(900, 600)
        self.configure(bg="white")

        # Configuración de estilo y tema
        self.style = ttk.Style(self)
        self.style.theme_use('clam')

        # Definir colores y fuentes
        self.primary_color = "#007eaa"
        self.accent_color = "#00b4d8"
        self.bg_color = "white"
        self.text_color = "#121212"
        self.gray_text = "#555555"
        self.header_bg = self.primary_color
        self.footer_bg = "#f4f4f4"
        self.font_family = "Inter"

        # Configuración general de estilo
        self.style.configure("TFrame", background=self.bg_color)
        self.style.configure("Header.TFrame", background=self.header_bg)
        self.style.configure("Footer.TFrame", background=self.footer_bg)
        self.style.configure("Title.TLabel", font=(self.font_family, 18, "bold"), 
                            background=self.bg_color, foreground=self.text_color)
        self.style.configure("Subtitle.TLabel", font=(self.font_family, 14, "normal"), 
                            background=self.bg_color, foreground=self.gray_text)
        self.style.configure("Header.TLabel", font=(self.font_family, 24, "bold"), 
                            background=self.header_bg, foreground="white")
        self.style.configure("Button.TButton",
                             font=(self.font_family, 11, "bold"),
                             padding=8,
                             foreground="white",
                             background=self.accent_color)
        self.style.map("Button.TButton",
                       background=[("active", "#0096c7"), ("pressed", "#007ea7")])

        self.inventario = inventario
        self.current_user = None
        self.user_type = None  # 'cliente' or 'empleado' or 'administrador'
        self.cliente_mode = False  # Para diferenciar modo compra vs vista normal
        
        # Inicializar archivos CSV
        self.csv_files = {
            'automoviles': 'automoviles.csv',
            'motocicletas': 'motocicletas.csv',
            'camiones': 'camiones.csv',
            'clientes_auth': 'clientes_auth.csv',
            'empleados_auth': 'empleados_auth.csv', 
            'administradores_auth': 'administradores_auth.csv',
            'transacciones': 'transacciones.csv'
        }
        self.init_csv_files()
        self.init_auth_files()

        # Marcos de diseño
        self.header_frame = ttk.Frame(self, style="Header.TFrame", height=70)
        self.header_frame.pack(side="top", fill="x")

        self.content_frame = ttk.Frame(self, style="TFrame")
        self.content_frame.pack(side="top", fill="both", expand=True)

        self.footer_frame = ttk.Frame(self, style="Footer.TFrame", height=40)
        self.footer_frame.pack(side="bottom", fill="x")

        self._build_header()
        self._build_footer()

        # Contenedor de navegación del menú (dentro del header)
        self.menu_frame = ttk.Frame(self.header_frame, style="Header.TFrame")
        self.menu_frame.pack(side="right", padx=24, pady=10)

        # Gestión del contenedor de contenido principal
        self.current_screen = None

        # Mostrar nueva página de inicio
        self.show_landing_page()

        # Inicializar módulos de administrador al final
        if ADMIN_MODULES_AVAILABLE:
            self.admin_modules = AdminModules(self)
        else:
            self.admin_modules = None

    def init_csv_files(self):
        """Inicializar archivos CSV con datos de ejemplo si no existen"""
        # Crear directorio si no existe
        if not os.path.exists('.'):
            os.makedirs('.')
        
        # Datos de ejemplo para automóviles
        if not os.path.exists(self.csv_files['automoviles']):
            autos_data = {
                'ID': [1, 2, 3, 4, 5, 6],
                'Marca': ['Toyota', 'Honda', 'Ford', 'Chevrolet', 'Nissan', 'Hyundai'],
                'Modelo': ['Corolla', 'Civic', 'Focus', 'Cruze', 'Sentra', 'Elantra'],
                'Año': [2020, 2019, 2018, 2021, 2020, 2022],
                'Color': ['Blanco', 'Negro', 'Gris', 'Rojo', 'Azul', 'Plata'],
                'Precio': [15000.00, 17000.00, 13000.00, 18000.00, 16000.00, 19000.00],
                'Puertas': [4, 4, 4, 4, 4, 4],
                'Combustible': ['Gasolina', 'Gasolina', 'Diesel', 'Gasolina', 'Gasolina', 'Híbrido'],
                'Disponible': [True, True, True, True, True, True]
            }
            pd.DataFrame(autos_data).to_csv(self.csv_files['automoviles'], index=False)

        # Datos de ejemplo para motocicletas
        if not os.path.exists(self.csv_files['motocicletas']):
            motos_data = {
                'ID': [7, 8, 9, 10],
                'Marca': ['Yamaha', 'Honda', 'Kawasaki', 'Suzuki'],
                'Modelo': ['MT-07', 'CBR600RR', 'Ninja 300', 'GSX-R750'],
                'Año': [2022, 2021, 2020, 2019],
                'Color': ['Azul', 'Rojo', 'Verde', 'Negro'],
                'Precio': [7500.00, 9500.00, 5500.00, 8500.00],
                'Cilindrada': [689, 599, 296, 750],
                'Manubrio': ['Deportivo', 'Deportivo', 'Deportivo', 'Deportivo'],
                'Disponible': [True, True, True, True]
            }
            pd.DataFrame(motos_data).to_csv(self.csv_files['motocicletas'], index=False)

        # Datos de ejemplo para camiones
        if not os.path.exists(self.csv_files['camiones']):
            camiones_data = {
                'ID': [11, 12, 13],
                'Marca': ['Volvo', 'Mercedes-Benz', 'Scania'],
                'Modelo': ['FH', 'Actros', 'R-Series'],
                'Año': [2017, 2019, 2020],
                'Color': ['Blanco', 'Azul', 'Rojo'],
                'Precio': [45000.00, 55000.00, 60000.00],
                'Carga_kg': [20000, 25000, 30000],
                'Ejes': [4, 6, 6],
                'Disponible': [True, True, True]
            }
            pd.DataFrame(camiones_data).to_csv(self.csv_files['camiones'], index=False)

    def init_auth_files(self):
        """Inicializar archivos CSV de autenticación con datos de ejemplo"""
        
        # Archivo de clientes con autenticación
        if not os.path.exists(self.csv_files['clientes_auth']):
            clientes_auth_data = {
                'ID': [1001, 1002, 1003],
                'Nombre': ['Juan', 'María', 'Carlos'],
                'Apellido': ['Pérez', 'González', 'Rodríguez'],
                'Clave': [self.hash_password('1234'), self.hash_password('5678'), self.hash_password('9012')],
                'Balance': [50000.00, 75000.00, 45000.00]
            }
            pd.DataFrame(clientes_auth_data).to_csv(self.csv_files['clientes_auth'], index=False)

        # Archivo de empleados con autenticación
        if not os.path.exists(self.csv_files['empleados_auth']):
            empleados_auth_data = {
                'ID': [2001, 2002, 2003],
                'Nombre': ['Pedro', 'Andrea', 'Miguel'],
                'Apellido': ['Silva', 'Herrera', 'Castro'],
                'Clave': [self.hash_password('emp1'), self.hash_password('emp2'), self.hash_password('emp3')],
                'Puesto': ['Vendedor Senior', 'Vendedora', 'Gerente de Ventas'],
                'Salario': [850000, 750000, 1200000]
            }
            pd.DataFrame(empleados_auth_data).to_csv(self.csv_files['empleados_auth'], index=False)

        # Archivo de administradores con autenticación
        if not os.path.exists(self.csv_files['administradores_auth']):
            admin_auth_data = {
                'ID': [3001, 3002],
                'Nombre': ['Admin', 'Supervisor'],
                'Apellido': ['Principal', 'General'],
                'Clave': [self.hash_password('admin123'), self.hash_password('super456')]
            }
            pd.DataFrame(admin_auth_data).to_csv(self.csv_files['administradores_auth'], index=False)

        # Archivo de transacciones
        if not os.path.exists(self.csv_files['transacciones']):
            transacciones_data = {
                'ID_Transaccion': [],
                'Fecha': [],
                'Tipo': [],  # 'Venta'
                'ID_Vehiculo': [],
                'Tipo_Vehiculo': [],
                'ID_Cliente': [],
                'ID_Empleado': [],
                'Monto': [],
                'Comision_Empleado': []
            }
            pd.DataFrame(transacciones_data).to_csv(self.csv_files['transacciones'], index=False)

    def hash_password(self, password: str) -> str:
        """Crear hash de la contraseña"""
        return hashlib.sha256(password.encode()).hexdigest()

    def load_vehicles_from_csv(self, vehicle_type):
        """Cargar vehículos desde archivo CSV específico"""
        try:
            if vehicle_type in self.csv_files:
                df = pd.read_csv(self.csv_files[vehicle_type])
                return df[df['Disponible'] == True]  # Solo vehículos disponibles
            return pd.DataFrame()
        except FileNotFoundError:
            messagebox.showerror("Error", f"No se encontró el archivo {self.csv_files[vehicle_type]}")
            return pd.DataFrame()

    def _build_header(self):
        # Texto del logo de marca a la izquierda
        logo = ttk.Label(self.header_frame, text="ChileAutos", style="Header.TLabel")
        logo.pack(side="left", padx=24, pady=10)

        # Botón de login arriba a la derecha
        self.btn_login = ttk.Button(self.header_frame, text="Login", style="Button.TButton", 
                                   command=self.show_login_popup)
        self.btn_login.pack(side="right", padx=24, pady=16)

    def _build_footer(self):
        footer_text = ttk.Label(self.footer_frame,
                                text="© 2024 ChileAutos - Todos los derechos reservados",
                                font=(self.font_family, 10),
                                background=self.footer_bg,
                                foreground="#808080")
        footer_text.pack(pady=10)

    def clear_content(self):
        """Limpiar el contenido actual"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        for widget in self.menu_frame.winfo_children():
            widget.destroy()

    def show_landing_page(self):
        """Mostrar la página de inicio con búsqueda centrada"""
        self.clear_content()

        container = ttk.Frame(self.content_frame, style="TFrame")
        container.pack(fill="both", expand=True, padx=60, pady=60)

        # Diseño con 2 columnas: izquierda - barra de búsqueda; derecha - imagen del auto
        container.columnconfigure(0, weight=2)
        container.columnconfigure(1, weight=1)

        # Lado izquierdo: Bloque de búsqueda
        search_frame = ttk.Frame(container, style="TFrame")
        search_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 40))

        welcome_lbl = ttk.Label(search_frame, text="Busca tu próximo vehículo", 
                               font=(self.font_family, 28, "bold"), foreground=self.text_color)
        welcome_lbl.pack(pady=(0,20))

        subtitle_lbl = ttk.Label(search_frame, text="Encuentra el auto perfecto con ChileAutos", 
                                font=(self.font_family, 16), foreground=self.gray_text)
        subtitle_lbl.pack(pady=(0,30))

        # Botón para búsqueda avanzada por tipo de vehículo
        btn_advanced_search = ttk.Button(search_frame, text="Búsqueda Avanzada por Tipo de Vehículo", 
                                        style="Button.TButton", command=self.show_vehicle_type_selection)
        btn_advanced_search.pack(pady=20, fill="x")

        # Barra de búsqueda rápida
        search_container = ttk.Frame(search_frame, style="TFrame")
        search_container.pack(fill="x", pady=(20, 0))

        ttk.Label(search_container, text="Búsqueda Rápida:", 
                 font=(self.font_family, 14, "bold")).pack(anchor="w")

        search_entry_frame = ttk.Frame(search_container, style="TFrame")
        search_entry_frame.pack(fill="x", pady=(10, 0))

        self.var_search = tk.StringVar()
        search_entry = ttk.Entry(search_entry_frame, textvariable=self.var_search, 
                                font=(self.font_family, 16), width=40)
        search_entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 12))

        btn_search = ttk.Button(search_entry_frame, text="Buscar", style="Button.TButton", 
                               command=self.perform_quick_search)
        btn_search.pack(side="left")

        # Área para mostrar información de resultados de búsqueda
        self.lbl_search_info = ttk.Label(search_frame, text="", 
                                        font=(self.font_family, 12), foreground=self.gray_text)
        self.lbl_search_info.pack(pady=(20,10))

        # Marco de resultados com tarjetas de vehículos desplazables
        self.search_results_frame = ttk.Frame(search_frame, style="TFrame")
        self.search_results_frame.pack(fill="both", expand=True)

    def show_vehicle_type_selection(self):
        """Mostrar ventana de selección de tipo de vehículo"""
        selection_window = tk.Toplevel(self)
        selection_window.title("Seleccionar Tipo de Vehículo")
        selection_window.geometry("400x300")
        selection_window.configure(bg=self.bg_color)
        selection_window.transient(self)
        selection_window.grab_set()

        # Centrar la ventana
        selection_window.geometry("+{}+{}".format(
            int(self.winfo_x() + self.winfo_width()/2 - 200),
            int(self.winfo_y() + self.winfo_height()/2 - 150)
        ))

        title_lbl = ttk.Label(selection_window, text="¿Qué tipo de vehículo buscas?", 
                             font=(self.font_family, 18, "bold"))
        title_lbl.pack(pady=30)

        # Botones para cada tipo de vehículo
        btn_autos = ttk.Button(selection_window, text="🚗 Automóviles", style="Button.TButton",
                              command=lambda: [selection_window.destroy(), 
                                             self.show_vehicle_catalog('automoviles')])
        btn_autos.pack(fill="x", padx=50, pady=10)

        btn_motos = ttk.Button(selection_window, text="🏍️ Motocicletas", style="Button.TButton",
                              command=lambda: [selection_window.destroy(), 
                                             self.show_vehicle_catalog('motocicletas')])
        btn_motos.pack(fill="x", padx=50, pady=10)

        btn_camiones = ttk.Button(selection_window, text="🚛 Camiones", style="Button.TButton",
                                 command=lambda: [selection_window.destroy(), 
                                                self.show_vehicle_catalog('camiones')])
        btn_camiones.pack(fill="x", padx=50, pady=10)

        btn_cancel = ttk.Button(selection_window, text="Cancelar", style="Button.TButton",
                               command=selection_window.destroy)
        btn_cancel.pack(fill="x", padx=50, pady=20)

    def show_vehicle_catalog(self, vehicle_type):
        """Mostrar catálogo específico de vehículos con filtros"""
        self.clear_content()
        
        # Cargar datos del CSV
        df = self.load_vehicles_from_csv(vehicle_type)
        
        # Configurar títulos según el tipo
        titles = {
            'automoviles': 'Catálogo de Automóviles',
            'motocicletas': 'Catálogo de Motocicletas', 
            'camiones': 'Catálogo de Camiones'
        }
        
        # Contenedor principal
        main_container = ttk.Frame(self.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con título y botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.show_landing_page)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text=titles[vehicle_type], 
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
        self.catalog_inner_frame = ttk.Frame(canvas, style="TFrame")

        self.catalog_inner_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=self.catalog_inner_frame, anchor="nw")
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
        self.marca_var = tk.StringVar(value="Todas")
        marcas = ["Todas"] + sorted(df['Marca'].unique().tolist())
        marca_combo = ttk.Combobox(common_frame, textvariable=self.marca_var, values=marcas, 
                                  state="readonly", width=15)
        marca_combo.grid(row=0, column=1, padx=(0, 15))

        # Filtro por año
        ttk.Label(common_frame, text="Año desde:").grid(row=0, column=2, padx=(0, 5), sticky="w")
        self.año_desde_var = tk.StringVar(value="Todos")
        años = ["Todos"] + sorted([str(año) for año in df['Año'].unique()], reverse=True)
        año_combo = ttk.Combobox(common_frame, textvariable=self.año_desde_var, values=años, 
                                state="readonly", width=10)
        año_combo.grid(row=0, column=3, padx=(0, 15))

        # Filtro por precio máximo
        ttk.Label(common_frame, text="Precio máx:").grid(row=0, column=4, padx=(0, 5), sticky="w")
        self.precio_max_var = tk.StringVar()
        precio_entry = ttk.Entry(common_frame, textvariable=self.precio_max_var, width=12)
        precio_entry.grid(row=0, column=5, padx=(0, 15))

        # Filtros específicos según el tipo de vehículo
        specific_frame = ttk.Frame(parent, style="TFrame")
        specific_frame.pack(fill="x", pady=(10, 0))

        if vehicle_type == 'automoviles':
            # Filtro por combustible
            ttk.Label(specific_frame, text="Combustible:").grid(row=0, column=0, padx=(0, 5), sticky="w")
            self.combustible_var = tk.StringVar(value="Todos")
            combustibles = ["Todos"] + sorted(df['Combustible'].unique().tolist())
            combustible_combo = ttk.Combobox(specific_frame, textvariable=self.combustible_var, 
                                           values=combustibles, state="readonly", width=15)
            combustible_combo.grid(row=0, column=1, padx=(0, 15))

        elif vehicle_type == 'motocicletas':
            # Filtro por cilindrada
            ttk.Label(specific_frame, text="Cilindrada mín:").grid(row=0, column=0, padx=(0, 5), sticky="w")
            self.cilindrada_min_var = tk.StringVar()
            cilindrada_entry = ttk.Entry(specific_frame, textvariable=self.cilindrada_min_var, width=12)
            cilindrada_entry.grid(row=0, column=1, padx=(0, 15))

        elif vehicle_type == 'camiones':
            # Filtro por capacidad de carga
            ttk.Label(specific_frame, text="Carga mín (kg):").grid(row=0, column=0, padx=(0, 5), sticky="w")
            self.carga_min_var = tk.StringVar()
            carga_entry = ttk.Entry(specific_frame, textvariable=self.carga_min_var, width=12)
            carga_entry.grid(row=0, column=1, padx=(0, 15))

        # Botón de aplicar filtros
        btn_filter = ttk.Button(parent, text="Aplicar Filtros", style="Button.TButton",
                               command=lambda: self.apply_filters(vehicle_type))
        btn_filter.pack(pady=(15, 0))

        # Guardar referencia del DataFrame original para filtros
        self.original_df = df.copy()
        self.current_vehicle_type = vehicle_type

    def apply_filters(self, vehicle_type):
        """Aplicar filtros seleccionados"""
        df = self.original_df.copy()

        # Aplicar filtro de marca
        if self.marca_var.get() != "Todas":
            df = df[df['Marca'] == self.marca_var.get()]

        # Aplicar filtro de año
        if self.año_desde_var.get() != "Todos":
            año_desde = int(self.año_desde_var.get())
            df = df[df['Año'] >= año_desde]

        # Aplicar filtro de precio máximo
        if self.precio_max_var.get().strip():
            try:
                precio_max = float(self.precio_max_var.get())
                df = df[df['Precio'] <= precio_max]
            except ValueError:
                messagebox.showerror("Error", "Precio máximo debe ser un número válido")
                return

        # Aplicar filtros específicos
        if vehicle_type == 'automoviles' and hasattr(self, 'combustible_var'):
            if self.combustible_var.get() != "Todos":
                df = df[df['Combustible'] == self.combustible_var.get()]

        elif vehicle_type == 'motocicletas' and hasattr(self, 'cilindrada_min_var'):
            if self.cilindrada_min_var.get().strip():
                try:
                    cilindrada_min = int(self.cilindrada_min_var.get())
                    df = df[df['Cilindrada'] >= cilindrada_min]
                except ValueError:
                    messagebox.showerror("Error", "Cilindrada mínima debe ser un número válido")
                    return

        elif vehicle_type == 'camiones' and hasattr(self, 'carga_min_var'):
            if self.carga_min_var.get().strip():
                try:
                    carga_min = float(self.carga_min_var.get())
                    df = df[df['Carga_kg'] >= carga_min]
                except ValueError:
                    messagebox.showerror("Error", "Carga mínima debe ser un número válido")
                    return

        # Mostrar resultados filtrados
        self.display_vehicles(df, vehicle_type)

    def display_vehicles(self, df, vehicle_type):
        """Mostrar vehículos en formato de tarjetas"""
        # Limpiar resultados anteriores
        for widget in self.catalog_inner_frame.winfo_children():
            widget.destroy()

        if df.empty:
            no_results_lbl = ttk.Label(self.catalog_inner_frame, 
                                      text="No se encontraron vehículos con los filtros aplicados.",
                                      font=(self.font_family, 16), foreground=self.gray_text)
            no_results_lbl.pack(pady=50)
            return

        # Mostrar cantidad de resultados
        count_lbl = ttk.Label(self.catalog_inner_frame, 
                             text=f"Encontrados: {len(df)} vehículo(s)",
                             font=(self.font_family, 14, "bold"), foreground=self.text_color)
        count_lbl.pack(pady=(0, 20))

        # Mostrar tarjetas de vehículos en grid
        cards_frame = ttk.Frame(self.catalog_inner_frame, style="TFrame")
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

        # Imagen placeholder del vehículo
        img_placeholder = tk.Label(card, width=30, height=8, bg="#e0f7fa", fg=self.primary_color,
                                  text=f"{vehicle['Marca']}\n{vehicle['Modelo']}",
                                  font=(self.font_family, 14, "bold"),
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
        if self.user_type == "cliente":
            # Cliente puede comprar y solicitar prueba
            btn_test_drive = ttk.Button(btn_frame, text="🚗 Solicitar Prueba", style="Button.TButton",
                                       command=lambda v_id=vehicle['ID']: self.solicitar_prueba(v_id))
            btn_test_drive.pack(fill="x", pady=(0, 8))

            btn_purchase = ttk.Button(btn_frame, text="💰 Comprar Vehículo", style="Button.TButton",
                                     command=lambda v_id=vehicle['ID']: self.comprar_vehiculo(v_id))
            btn_purchase.pack(fill="x")
        elif self.user_type == "empleado":
            # Empleado puede vender
            btn_sell = ttk.Button(btn_frame, text="🤝 Vender Vehículo", style="Button.TButton",
                                 command=lambda v_id=vehicle['ID']: self.vender_vehiculo(v_id))
            btn_sell.pack(fill="x")
        else:
            # Visitante sin login solo puede solicitar prueba
            btn_test_drive = ttk.Button(btn_frame, text="🚗 Solicitar Prueba", style="Button.TButton",
                                       command=lambda v_id=vehicle['ID']: self.solicitar_prueba(v_id))
            btn_test_drive.pack(fill="x")

        return card

    def vender_vehiculo(self, vehicle_id):
        """Vender vehículo (para empleados)"""
        if not self.current_user or self.user_type != "empleado":
            messagebox.showwarning("Advertencia", "Debe estar logueado como empleado para vender vehículos.")
            return
        
        # Buscar el vehículo
        vehicle_found = None
        vehicle_type = None
        
        for v_type in ['automoviles', 'motocicletas', 'camiones']:
            df = self.load_vehicles_from_csv(v_type)
            vehicle_row = df[df['ID'] == vehicle_id]
            if not vehicle_row.empty:
                vehicle_found = vehicle_row.iloc[0]
                vehicle_type = v_type
                break
        
        if vehicle_found is None:
            messagebox.showerror("Error", "Vehículo no encontrado.")
            return
        
        # Mostrar ventana para seleccionar cliente
        self.show_client_selection_for_sale(vehicle_id, vehicle_type, vehicle_found)

    def show_client_selection_for_sale(self, vehicle_id, vehicle_type, vehicle_info):
        """Mostrar ventana para seleccionar cliente para la venta"""
        selection_window = tk.Toplevel(self)
        selection_window.title("Seleccionar Cliente para Venta")
        selection_window.geometry("600x400")
        selection_window.configure(bg=self.bg_color)
        selection_window.transient(self)
        selection_window.grab_set()

        # Centrar la ventana
        selection_window.geometry("+{}+{}".format(
            int(self.winfo_x() + self.winfo_width()/2 - 300),
            int(self.winfo_y() + self.winfo_height()/2 - 200)
        ))

        # Información del vehículo
        ttk.Label(selection_window, text=f"Vender: {vehicle_info['Marca']} {vehicle_info['Modelo']}", 
                 font=(self.font_family, 16, "bold")).pack(pady=10)
        ttk.Label(selection_window, text=f"Precio: ${vehicle_info['Precio']:,.2f}", 
                 font=(self.font_family, 14), foreground=self.accent_color).pack(pady=5)

        # Lista de clientes
        ttk.Label(selection_window, text="Seleccione el cliente:", 
                 font=(self.font_family, 12, "bold")).pack(pady=(20, 10))

        # Frame para lista de clientes
        clients_frame = ttk.Frame(selection_window)
        clients_frame.pack(fill="both", expand=True, padx=20, pady=10)

        try:
            df_clientes = pd.read_csv(self.csv_files['clientes_auth'])
            
            if df_clientes.empty:
                ttk.Label(clients_frame, text="No hay clientes registrados.", 
                         font=(self.font_family, 12)).pack(pady=20)
            else:
                # Crear lista scrollable de clientes
                canvas = tk.Canvas(clients_frame, background=self.bg_color, highlightthickness=0)
                scrollbar = ttk.Scrollbar(clients_frame, orient="vertical", command=canvas.yview)
                scrollable_frame = ttk.Frame(canvas, style="TFrame")
                
                scrollable_frame.bind(
                    "<Configure>",
                    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
                )
                canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
                canvas.configure(yscrollcommand=scrollbar.set)
                
                canvas.pack(side="left", fill="both", expand=True)
                scrollbar.pack(side="right", fill="y")
                
                # Agregar clientes a la lista
                for _, cliente in df_clientes.iterrows():
                    client_frame = ttk.Frame(scrollable_frame, padding=10, relief="raised", borderwidth=1)
                    client_frame.pack(fill="x", pady=2, padx=5)
                    
                    info_text = f"ID: {cliente['ID']} - {cliente['Nombre']} {cliente['Apellido']} - Balance: ${cliente['Balance']:,.2f}"
                    ttk.Label(client_frame, text=info_text, font=(self.font_family, 10)).pack(side="left")
                    
                    # Verificar si el cliente tiene suficiente balance
                    if cliente['Balance'] >= vehicle_info['Precio']:
                        btn_select = ttk.Button(client_frame, text="Seleccionar", style="Button.TButton",
                                               command=lambda c_id=cliente['ID']: self.confirm_sale(
                                                   vehicle_id, vehicle_type, c_id, vehicle_info['Precio'], selection_window))
                        btn_select.pack(side="right")
                    else:
                        ttk.Label(client_frame, text="Balance insuficiente", 
                                 foreground="red", font=(self.font_family, 10)).pack(side="right")
                        
        except FileNotFoundError:
            ttk.Label(clients_frame, text="Error: No se pudo cargar la lista de clientes.", 
                     font=(self.font_family, 12)).pack(pady=20)

        # Botón cancelar
        ttk.Button(selection_window, text="Cancelar", style="Button.TButton",
                  command=selection_window.destroy).pack(pady=10)

    def confirm_sale(self, vehicle_id, vehicle_type, cliente_id, precio, window):
        """Confirmar la venta del vehículo"""
        window.destroy()
        
        # Confirmar venta
        result = messagebox.askyesno("Confirmar Venta", 
                                   f"¿Confirma la venta del vehículo por ${precio:,.2f}?")
        
        if result:
            try:
                # Actualizar balance del cliente
                df_clientes = pd.read_csv(self.csv_files['clientes_auth'])
                cliente_index = df_clientes[df_clientes['ID'] == cliente_id].index[0]
                df_clientes.loc[cliente_index, 'Balance'] -= precio
                df_clientes.to_csv(self.csv_files['clientes_auth'], index=False)
                
                # Marcar vehículo como vendido
                df_vehiculos = pd.read_csv(self.csv_files[vehicle_type])
                df_vehiculos.loc[df_vehiculos['ID'] == vehicle_id, 'Disponible'] = False
                df_vehiculos.to_csv(self.csv_files[vehicle_type], index=False)
                
                # Registrar transacción
                self.registrar_transaccion(vehicle_id, vehicle_type, cliente_id, 
                                         self.current_user['id'], precio, "venta")
                
                messagebox.showinfo("Venta Exitosa", 
                                   f"Venta registrada exitosamente.\n"
                                   f"Comisión generada: ${precio * 0.05:,.2f}")
                
                # Refrescar vista
                if hasattr(self, 'current_vehicle_type'):
                    self.apply_filters(self.current_vehicle_type)
                    
            except Exception as e:
                messagebox.showerror("Error", f"Error al procesar la venta: {e}")

    def perform_quick_search(self):
        """Búsqueda rápida en todos los tipos de vehículos"""
        term = self.var_search.get().strip().lower()
        if not term:
            messagebox.showwarning("Advertencia", "Ingrese un término de búsqueda")
            return

        # Buscar en todos los CSV
        results = []
        for vehicle_type in self.csv_files.keys():
            df = self.load_vehicles_from_csv(vehicle_type)
            # Filtrar por marca o modelo que contenga el término
            filtered = df[
                (df['Marca'].str.lower().str.contains(term, na=False)) |
                (df['Modelo'].str.lower().str.contains(term, na=False))
            ]
            for _, vehicle in filtered.iterrows():
                results.append((vehicle, vehicle_type))

        self.show_quick_search_results(results, term)

    def show_quick_search_results(self, results, search_term):
        """Mostrar resultados de búsqueda rápida"""
        # Limpiar el área de resultados si existe
        for widget in self.search_results_frame.winfo_children():
            widget.destroy()

        if not results:
            self.lbl_search_info.config(text=f"No se encontraron vehículos para '{search_term}'.")
            return

        self.lbl_search_info.config(text=f"{len(results)} vehículo(s) encontrados para '{search_term}':")

        # Crear área desplazable para resultados
        canvas = tk.Canvas(self.search_results_frame, background=self.bg_color, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.search_results_frame, orient="vertical", command=canvas.yview)
        results_inner_frame = ttk.Frame(canvas, style="TFrame")

        results_inner_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=results_inner_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mostrar resultados como tarjetas en grid
        max_cols = 2
        row = 0
        col = 0
        padding = 12

        for vehicle_data, vehicle_type in results:
            card = self.create_vehicle_card(results_inner_frame, vehicle_data, vehicle_type)
            card.grid(row=row, column=col, padx=padding, pady=padding, sticky="nsew")

            col += 1
            if col >= max_cols:
                col = 0
                row += 1

        # Configurar peso de columnas
        for c in range(max_cols):
            results_inner_frame.columnconfigure(c, weight=1)

    def show_login_popup(self):
        """Mostrar ventana emergente con opciones de login"""
        def on_closing():
            login_window.destroy()

        login_window = tk.Toplevel(self)
        login_window.title("Iniciar sesión")
        login_window.geometry("400x280")
        login_window.configure(bg=self.bg_color)
        login_window.transient(self)
        login_window.grab_set()

        lbl_title = ttk.Label(login_window, text="Seleccione tipo de usuario", 
                             font=(self.font_family, 16, "bold"))
        lbl_title.pack(pady=16)

        btn_cliente = ttk.Button(login_window, text="👤 Ingresar como Cliente", style="Button.TButton",
                                command=lambda: [login_window.destroy(), self.show_cliente_login()])
        btn_cliente.pack(fill="x", padx=32, pady=8)

        btn_cliente_register = ttk.Button(login_window, text="📋 Registrarse como Cliente", style="Button.TButton",
                                         command=lambda: [login_window.destroy(), self.show_cliente_register()])
        btn_cliente_register.pack(fill="x", padx=32, pady=8)

        btn_empleado = ttk.Button(login_window, text="👨‍💼 Ingresar como Empleado", style="Button.TButton",
                                 command=lambda: [login_window.destroy(), self.show_empleado_login()])
        btn_empleado.pack(fill="x", padx=32, pady=8)

        btn_admin = ttk.Button(login_window, text="👑 Ingresar como Administrador", style="Button.TButton",
                              command=lambda: [login_window.destroy(), self.show_admin_login()])
        btn_admin.pack(fill="x", padx=32, pady=8)

        btn_cancel = ttk.Button(login_window, text="Cancelar", style="Button.TButton",
                               command=on_closing)
        btn_cancel.pack(fill="x", padx=32, pady=8)

    # Métodos de login y funcionalidad (mantenidos iguales pero implementados)
    def show_cliente_login(self):
        """Mostrar formulario de login para cliente"""
        self.clear_content()
        
        frame = ttk.Frame(self.content_frame, padding=24, style='TFrame')
        frame.pack(pady=40, padx=360, fill='x')

        ttk.Label(frame, text="🔐 Login Cliente", font=(self.font_family, 18, "bold"), 
                 foreground=self.text_color).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        ttk.Label(frame, text="ID Cliente:", font=(self.font_family, 12)).grid(row=1, column=0, sticky='w', pady=8)
        self.ent_cliente_id = ttk.Entry(frame, font=(self.font_family, 12))
        self.ent_cliente_id.grid(row=1, column=1, sticky='ew')

        ttk.Label(frame, text="Nombre:", font=(self.font_family, 12)).grid(row=2, column=0, sticky='w', pady=8)
        self.ent_cliente_nombre = ttk.Entry(frame, font=(self.font_family, 12))
        self.ent_cliente_nombre.grid(row=2, column=1, sticky='ew')

        ttk.Label(frame, text="Contraseña:", font=(self.font_family, 12)).grid(row=3, column=0, sticky='w', pady=8)
        self.ent_cliente_password = ttk.Entry(frame, font=(self.font_family, 12), show="*")
        self.ent_cliente_password.grid(row=3, column=1, sticky='ew')

        frame.columnconfigure(1, weight=1)

        btn_login = ttk.Button(frame, text="Iniciar Sesión", style="Button.TButton", 
                              command=self.validate_cliente)
        btn_login.grid(row=4, column=0, columnspan=2, sticky='ew', pady=20)

        # Separador
        separator = ttk.Separator(frame, orient='horizontal')
        separator.grid(row=5, column=0, columnspan=2, sticky='ew', pady=10)

        # Botón para crear nueva cuenta
        btn_new_user = ttk.Button(frame, text="Crear Nueva Cuenta", style="Button.TButton", 
                                 command=self.show_cliente_register)
        btn_new_user.grid(row=6, column=0, columnspan=2, sticky='ew', pady=10)

        btn_back = ttk.Button(frame, text="← Volver", style="Button.TButton", 
                             command=lambda: [self.clear_content(), self.show_landing_page()])
        btn_back.grid(row=7, column=0, columnspan=2, sticky='ew')

    def show_cliente_register(self):
        """Mostrar formulario de registro para cliente"""
        self.clear_content()
        
        frame = ttk.Frame(self.content_frame, padding=24, style='TFrame')
        frame.pack(pady=40, padx=360, fill='x')

        ttk.Label(frame, text="🔐 Registro Cliente", font=(self.font_family, 18, "bold"), 
                 foreground=self.text_color).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        ttk.Label(frame, text="ID Cliente:", font=(self.font_family, 12)).grid(row=1, column=0, sticky='w', pady=8)
        self.ent_cliente_id = ttk.Entry(frame, font=(self.font_family, 12))
        self.ent_cliente_id.grid(row=1, column=1, sticky='ew')

        ttk.Label(frame, text="Nombre:", font=(self.font_family, 12)).grid(row=2, column=0, sticky='w', pady=8)
        self.ent_cliente_nombre = ttk.Entry(frame, font=(self.font_family, 12))
        self.ent_cliente_nombre.grid(row=2, column=1, sticky='ew')

        ttk.Label(frame, text="Apellido:", font=(self.font_family, 12)).grid(row=3, column=0, sticky='w', pady=8)
        self.ent_cliente_apellido = ttk.Entry(frame, font=(self.font_family, 12))
        self.ent_cliente_apellido.grid(row=3, column=1, sticky='ew')

        ttk.Label(frame, text="Contraseña:", font=(self.font_family, 12)).grid(row=4, column=0, sticky='w', pady=8)
        self.ent_cliente_password = ttk.Entry(frame, font=(self.font_family, 12), show="*")
        self.ent_cliente_password.grid(row=4, column=1, sticky='ew')

        frame.columnconfigure(1, weight=1)

        btn_register = ttk.Button(frame, text="Registrar", style="Button.TButton", 
                                  command=self.register_cliente)
        btn_register.grid(row=5, column=0, columnspan=2, sticky='ew', pady=20)

        btn_back = ttk.Button(frame, text="← Volver", style="Button.TButton", 
                             command=lambda: [self.clear_content(), self.show_landing_page()])
        btn_back.grid(row=6, column=0, columnspan=2, sticky='ew')

    def register_cliente(self):
        """Registrar un nuevo cliente"""
        cliente_id = self.ent_cliente_id.get().strip()
        nombre = self.ent_cliente_nombre.get().strip()
        apellido = self.ent_cliente_apellido.get().strip()
        password = self.ent_cliente_password.get().strip()

        if not (cliente_id and nombre and apellido and password):
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        try:
            # Crear diccionario con los datos del nuevo cliente
            new_cliente = {
                'ID': [int(cliente_id)],
                'Nombre': [nombre],
                'Apellido': [apellido],
                'Clave': [self.hash_password(password)],
                'Balance': [0.0]  # Balance inicial
            }
            
            # Cargar clientes existentes
            df_clientes = pd.read_csv(self.csv_files['clientes_auth'])
            
            # Verificar si el ID ya existe
            if int(cliente_id) in df_clientes['ID'].values:
                messagebox.showerror("Error", "Ya existe un cliente con ese ID.")
                return
            
            # Crear DataFrame del nuevo cliente
            df_new = pd.DataFrame(new_cliente)
            
            # Concatenar con clientes existentes (reemplazo de append())
            df_clientes = pd.concat([df_clientes, df_new], ignore_index=True)
            
            # Guardar en CSV
            df_clientes.to_csv(self.csv_files['clientes_auth'], index=False)
            
            messagebox.showinfo("Éxito", "Cliente registrado exitosamente.")
            self.clear_content()
            self.show_landing_page()
            
        except ValueError:
            messagebox.showerror("Error", "El ID debe ser un número entero.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al registrar cliente: {str(e)}")

    def validate_cliente(self):
        """Validar credenciales de cliente"""
        try:
            client_id = int(self.ent_cliente_id.get())
        except ValueError:
            messagebox.showerror("Error", "ID Cliente debe ser un número válido.")
            return
        
        name = self.ent_cliente_nombre.get().strip()
        password = self.ent_cliente_password.get()
        
        if not (client_id and name and password):
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        # Verificar credenciales en CSV
        try:
            df_clientes = pd.read_csv(self.csv_files['clientes_auth'])
            cliente_row = df_clientes[
                (df_clientes['ID'] == client_id) & 
                (df_clientes['Nombre'].str.lower() == name.lower())
            ]
            
            if cliente_row.empty:
                messagebox.showerror("Error", "ID o nombre incorrectos.")
                return
            
            # Verificar contraseña
            stored_password_hash = cliente_row.iloc[0]['Clave']
            if self.hash_password(password) != stored_password_hash:
                messagebox.showerror("Error", "Contraseña incorrecta.")
                return
            
            # Login exitoso
            self.current_user = {
                'id': int(cliente_row.iloc[0]['ID']),
                'nombre': cliente_row.iloc[0]['Nombre'],
                'apellido': cliente_row.iloc[0]['Apellido'],
                'balance': float(cliente_row.iloc[0]['Balance']),
                'tipo': 'cliente'
            }
            self.user_type = "cliente"
            self.show_cliente_menu()
            
        except FileNotFoundError:
            messagebox.showerror("Error", "Sistema de usuarios no inicializado.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al validar credenciales: {e}")

    def show_cliente_menu(self):
        """Mostrar menú principal del cliente"""
        self.clear_content()
        
        # Actualizar header para mostrar usuario logueado
        for widget in self.menu_frame.winfo_children():
            widget.destroy()
        
        # Mostrar nombre y balance en el header
        user_info = f"{self.current_user['nombre']} {self.current_user['apellido']} | Balance: ${self.current_user['balance']:,.2f}"
        user_lbl = ttk.Label(self.menu_frame, text=user_info, style="Header.TLabel")
        user_lbl.pack(side="left", padx=(0, 20))
        
        btn_logout = ttk.Button(self.menu_frame, text="Cerrar Sesión", style="Button.TButton",
                               command=self.logout)
        btn_logout.pack(side="left")

        # Contenido principal del menú del cliente
        container = ttk.Frame(self.content_frame, style="TFrame")
        container.pack(fill="both", expand=True, padx=60, pady=40)

        # Botón volver en la esquina superior izquierda
        btn_back = ttk.Button(container, text="← Volver al Menú Principal", style="Button.TButton",
                             command=self.logout)
        btn_back.pack(anchor="nw", pady=(0, 20))

        welcome_lbl = ttk.Label(container, text=f"👤 Panel del Cliente", 
                               font=(self.font_family, 28, "bold"), foreground=self.text_color)
        welcome_lbl.pack(pady=(0,30))

        # Botones del menú principal
        btn_browse = ttk.Button(container, text="🚗 Buscar y Comprar Vehículos", style="Button.TButton",
                               command=self.show_vehicle_type_selection_cliente)
        btn_browse.pack(fill="x", pady=10, ipady=15)

        btn_history = ttk.Button(container, text="📜 Mi Historial de Compras", style="Button.TButton",
                                command=self.show_purchase_history)
        btn_history.pack(fill="x", pady=10, ipady=15)

        # Mostrar balance de manera destacada
        balance_frame = ttk.Frame(container, style="TFrame", padding=20, relief="raised", borderwidth=2)
        balance_frame.pack(fill="x", pady=20)
        
        ttk.Label(balance_frame, text="💰 Balance Actual:", 
                 font=(self.font_family, 16, "bold")).pack()
        ttk.Label(balance_frame, text=f"${self.current_user['balance']:,.2f}", 
                 font=(self.font_family, 24, "bold"), foreground=self.accent_color).pack()

    def show_empleado_login(self):
        """Mostrar formulario de login para empleado"""
        self.clear_content()
        
        frame = ttk.Frame(self.content_frame, padding=24, style="TFrame")
        frame.pack(pady=40, padx=360, fill="x")

        ttk.Label(frame, text="👨‍💼 Login Empleado", font=(self.font_family, 18, "bold"), 
                 foreground=self.text_color).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        ttk.Label(frame, text="ID Empleado:", font=(self.font_family, 12)).grid(row=1, column=0, sticky="w", pady=8)
        self.ent_empleado_id = ttk.Entry(frame, font=(self.font_family, 12))
        self.ent_empleado_id.grid(row=1, column=1, sticky="ew")

        ttk.Label(frame, text="Nombre:", font=(self.font_family, 12)).grid(row=2, column=0, sticky="w", pady=8)
        self.ent_empleado_nombre = ttk.Entry(frame, font=(self.font_family, 12))
        self.ent_empleado_nombre.grid(row=2, column=1, sticky="ew")

        ttk.Label(frame, text="Contraseña:", font=(self.font_family, 12)).grid(row=3, column=0, sticky="w", pady=8)
        self.ent_empleado_password = ttk.Entry(frame, font=(self.font_family, 12), show="*")
        self.ent_empleado_password.grid(row=3, column=1, sticky="ew")

        frame.columnconfigure(1, weight=1)

        btn_login = ttk.Button(frame, text="Iniciar Sesión", style="Button.TButton", 
                              command=self.validate_empleado)
        btn_login.grid(row=4, column=0, columnspan=2, sticky="ew", pady=20)

        btn_back = ttk.Button(frame, text="← Volver", style="Button.TButton", 
                             command=lambda: [self.clear_content(), self.show_landing_page()])
        btn_back.grid(row=5, column=0, columnspan=2, sticky="ew")

    def validate_empleado(self):
        """Validar credenciales de empleado"""
        try:
            emp_id = int(self.ent_empleado_id.get())
        except ValueError:
            messagebox.showerror("Error", "ID Empleado debe ser un número válido.")
            return
        
        name = self.ent_empleado_nombre.get().strip()
        password = self.ent_empleado_password.get()
        
        if not (emp_id and name and password):
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        # Verificar credenciales en CSV
        try:
            df_empleados = pd.read_csv(self.csv_files['empleados_auth'])
            empleado_row = df_empleados[
                (df_empleados['ID'] == emp_id) & 
                (df_empleados['Nombre'].str.lower() == name.lower())
            ]
            
            if empleado_row.empty:
                messagebox.showerror("Error", "ID o nombre incorrectos.")
                return
            
            # Verificar contraseña
            stored_password_hash = empleado_row.iloc[0]['Clave']
            if self.hash_password(password) != stored_password_hash:
                messagebox.showerror("Error", "Contraseña incorrecta.")
                return
            
            # Login exitoso
            self.current_user = {
                'id': int(empleado_row.iloc[0]['ID']),
                'nombre': empleado_row.iloc[0]['Nombre'],
                'apellido': empleado_row.iloc[0]['Apellido'],
                'puesto': empleado_row.iloc[0]['Puesto'],
                'salario': float(empleado_row.iloc[0]['Salario']),
                'tipo': 'empleado'
            }
            self.user_type = "empleado"
            self.show_empleado_menu()
            
        except FileNotFoundError:
            messagebox.showerror("Error", "Sistema de usuarios no inicializado.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al validar credenciales: {e}")

    def show_empleado_menu(self):
        """Mostrar menú principal del empleado"""
        self.clear_content()
        
        # Actualizar header
        for widget in self.menu_frame.winfo_children():
            widget.destroy()
        
        user_info = f"👨‍💼 {self.current_user['nombre']} {self.current_user['apellido']} - {self.current_user['puesto']}"
        user_lbl = ttk.Label(self.menu_frame, text=user_info, style="Header.TLabel")
        user_lbl.pack(side="left", padx=(0, 20))
        
        btn_logout = ttk.Button(self.menu_frame, text="Cerrar Sesión", style="Button.TButton",
                               command=self.logout)
        btn_logout.pack(side="left")

        # Contenido del menú del empleado
        container = ttk.Frame(self.content_frame, style="TFrame")
        container.pack(fill="both", expand=True, padx=60, pady=40)

        # Botón volver
        btn_back = ttk.Button(container, text="← Volver al Menú Principal", style="Button.TButton",
                             command=self.logout)
        btn_back.pack(anchor="nw", pady=(0, 20))

        welcome_lbl = ttk.Label(container, text="👨‍💼 Panel del Empleado", 
                               font=(self.font_family, 28, "bold"), foreground=self.text_color)
        welcome_lbl.pack(pady=(0,30))

        # Botones del menú
        btn_sell = ttk.Button(container, text="🚗 Vender Vehículos", style="Button.TButton",
                             command=self.show_vehicle_type_selection_empleado)
        btn_sell.pack(fill="x", pady=10, ipady=15)

        btn_clients = ttk.Button(container, text="👥 Ver Clientes Registrados", style="Button.TButton",
                                command=self.show_clients_list)
        btn_clients.pack(fill="x", pady=10, ipady=15)

        btn_sales = ttk.Button(container, text="📊 Mis Ventas", style="Button.TButton",
                              command=self.show_employee_sales)
        btn_sales.pack(fill="x", pady=10, ipady=15)

    def show_admin_login(self):
        """Mostrar formulario de login para administrador"""
        self.clear_content()
        
        frame = ttk.Frame(self.content_frame, padding=24, style="TFrame")
        frame.pack(pady=40, padx=360, fill="x")

        ttk.Label(frame, text="👑 Login Administrador", font=(self.font_family, 18, "bold"), 
                 foreground=self.text_color).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        ttk.Label(frame, text="ID Administrador:", font=(self.font_family, 12)).grid(row=1, column=0, sticky="w", pady=8)
        self.ent_admin_id = ttk.Entry(frame, font=(self.font_family, 12))
        self.ent_admin_id.grid(row=1, column=1, sticky="ew")

        ttk.Label(frame, text="Nombre:", font=(self.font_family, 12)).grid(row=2, column=0, sticky="w", pady=8)
        self.ent_admin_nombre = ttk.Entry(frame, font=(self.font_family, 12))
        self.ent_admin_nombre.grid(row=2, column=1, sticky="ew")

        ttk.Label(frame, text="Contraseña:", font=(self.font_family, 12)).grid(row=3, column=0, sticky="w", pady=8)
        self.ent_admin_password = ttk.Entry(frame, font=(self.font_family, 12), show="*")
        self.ent_admin_password.grid(row=3, column=1, sticky="ew")

        frame.columnconfigure(1, weight=1)

        btn_login = ttk.Button(frame, text="Iniciar Sesión", style="Button.TButton", 
                              command=self.validate_admin)
        btn_login.grid(row=4, column=0, columnspan=2, sticky="ew", pady=20)

        btn_back = ttk.Button(frame, text="← Volver", style="Button.TButton", 
                             command=lambda: [self.clear_content(), self.show_landing_page()])
        btn_back.grid(row=5, column=0, columnspan=2, sticky="ew")

    def validate_admin(self):
        """Validar credenciales de administrador"""
        try:
            admin_id = int(self.ent_admin_id.get())
        except ValueError:
            messagebox.showerror("Error", "ID Administrador debe ser un número válido.")
            return
        
        name = self.ent_admin_nombre.get().strip()
        password = self.ent_admin_password.get()
        
        if not (admin_id and name and password):
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        # Verificar credenciales en CSV
        try:
            df_admins = pd.read_csv(self.csv_files['administradores_auth'])
            admin_row = df_admins[
                (df_admins['ID'] == admin_id) & 
                (df_admins['Nombre'].str.lower() == name.lower())
            ]
            
            if admin_row.empty:
                messagebox.showerror("Error", "ID o nombre incorrectos.")
                return
            
            # Verificar contraseña
            stored_password_hash = admin_row.iloc[0]['Clave']
            if self.hash_password(password) != stored_password_hash:
                messagebox.showerror("Error", "Contraseña incorrecta.")
                return
            
            # Login exitoso
            self.current_user = {
                'id': int(admin_row.iloc[0]['ID']),
                'nombre': admin_row.iloc[0]['Nombre'],
                'apellido': admin_row.iloc[0]['Apellido'],
                'tipo': 'administrador'
            }
            self.user_type = "administrador"
            self.show_admin_menu()
            
        except FileNotFoundError:
            messagebox.showerror("Error", "Sistema de usuarios no inicializado.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al validar credenciales: {e}")

    def show_admin_menu(self):
        """Mostrar menú principal del administrador"""
        self.clear_content()
        
        # Actualizar header
        for widget in self.menu_frame.winfo_children():
            widget.destroy()
        
        user_info = f"👑 {self.current_user['nombre']} {self.current_user['apellido']} - Administrador"
        user_lbl = ttk.Label(self.menu_frame, text=user_info, style="Header.TLabel")
        user_lbl.pack(side="left", padx=(0, 20))
        
        btn_logout = ttk.Button(self.menu_frame, text="Cerrar Sesión", style="Button.TButton",
                               command=self.logout)
        btn_logout.pack(side="left")

        # Contenido del menú del administrador
        container = ttk.Frame(self.content_frame, style="TFrame")
        container.pack(fill="both", expand=True, padx=60, pady=40)

        # Botón volver
        btn_back = ttk.Button(container, text="← Volver al Menú Principal", style="Button.TButton",
                             command=self.logout)
        btn_back.pack(anchor="nw", pady=(0, 20))

        welcome_lbl = ttk.Label(container, text="👑 Panel del Administrador", 
                               font=(self.font_family, 28, "bold"), foreground=self.text_color)
        welcome_lbl.pack(pady=(0,30))

        # Crear grid 2x2
        buttons_frame = ttk.Frame(container, style="TFrame")
        buttons_frame.pack(fill="both", expand=True)

        # Configurar grid 2x2
        buttons_frame.columnconfigure(0, weight=1)
        buttons_frame.columnconfigure(1, weight=1)

        # Botones de administración
        btn_vehicles = ttk.Button(buttons_frame, text="🚗 Administrar Vehículos", style="Button.TButton",
                                 command=self.show_admin_vehicles)
        btn_vehicles.grid(row=0, column=0, padx=10, pady=10, sticky="ew", ipady=20)

        btn_clients = ttk.Button(buttons_frame, text="👥 Administrar Clientes", style="Button.TButton",
                                command=self.show_admin_clients)
        btn_clients.grid(row=0, column=1, padx=10, pady=10, sticky="ew", ipady=20)

        btn_employees = ttk.Button(buttons_frame, text="👨‍💼 Administrar Empleados", style="Button.TButton",
                                  command=self.show_admin_employees)
        btn_employees.grid(row=1, column=0, padx=10, pady=10, sticky="ew", ipady=20)

        btn_dashboard = ttk.Button(buttons_frame, text="📊 Dashboard Financiero", style="Button.TButton",
                                  command=self.show_admin_dashboard)
        btn_dashboard.grid(row=1, column=1, padx=10, pady=10, sticky="ew", ipady=20)

    def solicitar_prueba(self, vehicle_id):
        """Solicitar prueba de manejo"""
        if not self.current_user:
            messagebox.showwarning("Advertencia", "Debe iniciar sesión para solicitar una prueba.")
            return
        
        messagebox.showinfo("Prueba Solicitada", 
                           f"Prueba de manejo solicitada para el vehículo ID: {vehicle_id}\n"
                           f"Cliente: {self.current_user.get_nombre_completo()}\n"
                           "Nos pondremos en contacto pronto.")

    def comprar_vehiculo(self, vehicle_id):
        """Comprar vehículo (para clientes)"""
        if not self.current_user or self.user_type != "cliente":
            messagebox.showwarning("Advertencia", "Debe iniciar sesión como cliente para comprar un vehículo.")
            return
        
        # Buscar el vehículo en los CSV
        vehicle_found = None
        vehicle_type = None
        
        for v_type in ['automoviles', 'motocicletas', 'camiones']:
            df = self.load_vehicles_from_csv(v_type)
            vehicle_row = df[df['ID'] == vehicle_id]
            if not vehicle_row.empty:
                vehicle_found = vehicle_row.iloc[0]
                vehicle_type = v_type
                break
        
        if vehicle_found is None:
            messagebox.showerror("Error", "Vehículo no encontrado.")
            return

        # Verificar balance disponible
        precio = vehicle_found['Precio']
        if precio > self.current_user['balance']:
            messagebox.showerror("Error", 
                               f"Balance insuficiente.\nPrecio: ${precio:,.2f}\n"
                               f"Balance disponible: ${self.current_user['balance']:,.2f}")
            return

        # Confirmar compra
        result = messagebox.askyesno("Confirmar Compra", 
                                   f"¿Confirma la compra del vehículo?\n\n"
                                   f"{vehicle_found['Marca']} {vehicle_found['Modelo']}\n"
                                   f"Precio: ${precio:,.2f}")
        
        if result:
            # Procesar compra
            self.current_user['balance'] -= precio
            
            # Actualizar balance en CSV de clientes
            df_clientes = pd.read_csv(self.csv_files['clientes_auth'])
            df_clientes.loc[df_clientes['ID'] == self.current_user['id'], 'Balance'] = self.current_user['balance']
            df_clientes.to_csv(self.csv_files['clientes_auth'], index=False)
            
            # Marcar vehículo como no disponible en CSV
            df = pd.read_csv(self.csv_files[vehicle_type])
            df.loc[df['ID'] == vehicle_id, 'Disponible'] = False
            df.to_csv(self.csv_files[vehicle_type], index=False)
            
            # Registrar transacción
            self.registrar_transaccion(vehicle_id, vehicle_type, self.current_user['id'], None, precio, "compra")
            
            messagebox.showinfo("Compra Exitosa", 
                               f"¡Felicitaciones! Ha comprado el vehículo.\n"
                               f"Balance restante: ${self.current_user['balance']:,.2f}")
            
            # Refrescar la vista actual si estamos en un catálogo
            if hasattr(self, 'current_vehicle_type'):
                self.apply_filters(self.current_vehicle_type)

    def registrar_transaccion(self, vehicle_id, vehicle_type, cliente_id, empleado_id, monto, tipo_transaccion):
        """Registrar una transacción en el CSV de transacciones"""
        try:
            # Cargar transacciones existentes
            df_transacciones = pd.read_csv(self.csv_files['transacciones'])
            
            # Generar nuevo ID de transacción
            new_id = len(df_transacciones) + 1
            
            # Calcular comisión del empleado (5% si hay empleado)
            comision = monto * 0.05 if empleado_id else 0
            
            # Crear nueva transacción
            nueva_transaccion = {
                'ID_Transaccion': new_id,
                'Fecha': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'Tipo': tipo_transaccion,
                'ID_Vehiculo': vehicle_id,
                'Tipo_Vehiculo': vehicle_type,
                'ID_Cliente': cliente_id,
                'ID_Empleado': empleado_id if empleado_id else '',
                'Monto': monto,
                'Comision_Empleado': comision
            }
            
            # Agregar al DataFrame y guardar
            df_transacciones = pd.concat([df_transacciones, pd.DataFrame([nueva_transaccion])], ignore_index=True)
            df_transacciones.to_csv(self.csv_files['transacciones'], index=False)
            
        except Exception as e:
            print(f"Error al registrar transacción: {e}")

    def show_vehicle_type_selection_cliente(self):
        """Mostrar selección de tipo de vehículo para clientes (con opción de compra)"""
        selection_window = tk.Toplevel(self)
        selection_window.title("Seleccionar Tipo de Vehículo - Comprar")
        selection_window.geometry("400x300")
        selection_window.configure(bg=self.bg_color)
        selection_window.transient(self)
        selection_window.grab_set()

        # Centrar la ventana
        selection_window.geometry("+{}+{}".format(
            int(self.winfo_x() + self.winfo_width()/2 - 200),
            int(self.winfo_y() + self.winfo_height()/2 - 150)
        ))

        title_lbl = ttk.Label(selection_window, text="¿Qué tipo de vehículo desea comprar?", 
                             font=(self.font_family, 16, "bold"))
        title_lbl.pack(pady=30)

        # Botones para cada tipo de vehículo
        btn_autos = ttk.Button(selection_window, text="🚗 Automóviles", style="Button.TButton",
                              command=lambda: [selection_window.destroy(), 
                                             self.show_vehicle_catalog_cliente('automoviles')])
        btn_autos.pack(fill="x", padx=50, pady=10)

        btn_motos = ttk.Button(selection_window, text="🏍️ Motocicletas", style="Button.TButton",
                              command=lambda: [selection_window.destroy(), 
                                             self.show_vehicle_catalog_cliente('motocicletas')])
        btn_motos.pack(fill="x", padx=50, pady=10)

        btn_camiones = ttk.Button(selection_window, text="🚛 Camiones", style="Button.TButton",
                                 command=lambda: [selection_window.destroy(), 
                                                self.show_vehicle_catalog_cliente('camiones')])
        btn_camiones.pack(fill="x", padx=50, pady=10)

        btn_cancel = ttk.Button(selection_window, text="Cancelar", style="Button.TButton",
                               command=selection_window.destroy)
        btn_cancel.pack(fill="x", padx=50, pady=20)

    def show_vehicle_catalog_cliente(self, vehicle_type):
        """Mostrar catálogo de vehículos para cliente (con botones de compra)"""
        # Reutilizar el método existente pero con modo cliente
        self.cliente_mode = True
        self.show_vehicle_catalog(vehicle_type)

    def show_purchase_history(self):
        """Mostrar historial de compras del cliente"""
        if not self.current_user or self.user_type != "cliente":
            messagebox.showerror("Error", "Debe estar logueado como cliente.")
            return
        
        self.clear_content()
        
        # Contenedor principal
        main_container = ttk.Frame(self.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.show_cliente_menu)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text="📜 Mi Historial de Compras", 
                             font=(self.font_family, 24, "bold"), foreground=self.text_color)
        title_lbl.pack(side="left", padx=(20, 0))

        # Cargar transacciones del cliente
        try:
            df_transacciones = pd.read_csv(self.csv_files['transacciones'])
            mis_compras = df_transacciones[df_transacciones['ID_Cliente'] == self.current_user['id']]
            
            if mis_compras.empty:
                no_purchases_lbl = ttk.Label(main_container, 
                                           text="No tiene compras registradas.",
                                           font=(self.font_family, 16), foreground=self.gray_text)
                no_purchases_lbl.pack(pady=50)
                return
            
            # Mostrar resumen
            total_gastado = mis_compras['Monto'].sum()
            num_compras = len(mis_compras)
            
            summary_frame = ttk.Frame(main_container, style="TFrame", padding=20, relief="raised", borderwidth=2)
            summary_frame.pack(fill="x", pady=(0, 20))
            
            ttk.Label(summary_frame, text="📊 Resumen de Compras", 
                     font=(self.font_family, 16, "bold")).pack()
            ttk.Label(summary_frame, text=f"Total de compras: {num_compras}", 
                     font=(self.font_family, 12)).pack()
            ttk.Label(summary_frame, text=f"Total gastado: ${total_gastado:,.2f}", 
                     font=(self.font_family, 12, "bold"), foreground=self.accent_color).pack()
            
            # Tabla de compras
            table_frame = ttk.Frame(main_container)
            table_frame.pack(fill="both", expand=True)
            columns = ("Fecha", "Tipo", "ID_Vehiculo", "Tipo_Vehiculo", "Monto", "Comision_Empleado")
            tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=120, anchor="center")
            for _, row in mis_compras.iterrows():
                tree.insert("", "end", values=(
                    row['Fecha'],
                    row['Tipo'],
                    row['ID_Vehiculo'],
                    row['Tipo_Vehiculo'],
                    f"${row['Monto']:.2f}",
                    f"${row['Comision_Empleado']:.2f}"
                ))
            scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            tree.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
        except FileNotFoundError:
            no_data_lbl = ttk.Label(main_container, 
                                   text="No hay datos de transacciones disponibles.",
                                   font=(self.font_family, 16), foreground=self.gray_text)
            no_data_lbl.pack(pady=50)
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar historial: {e}")

    def show_vehicle_type_selection_empleado(self):
        """Mostrar selección de tipo de vehículo para empleados (para vender)"""
        selection_window = tk.Toplevel(self)
        selection_window.title("Seleccionar Tipo de Vehículo - Vender")
        selection_window.geometry("400x300")
        selection_window.configure(bg=self.bg_color)
        selection_window.transient(self)
        selection_window.grab_set()

        # Centrar la ventana
        selection_window.geometry("+{}+{}".format(
            int(self.winfo_x() + self.winfo_width()/2 - 200),
            int(self.winfo_y() + self.winfo_height()/2 - 150)
        ))

        title_lbl = ttk.Label(selection_window, text="¿Qué tipo de vehículo desea vender?", 
                             font=(self.font_family, 16, "bold"))
        title_lbl.pack(pady=30)

        # Botones para cada tipo de vehículo
        btn_autos = ttk.Button(selection_window, text="🚗 Automóviles", style="Button.TButton",
                              command=lambda: [selection_window.destroy(), 
                                             self.show_vehicle_catalog_empleado('automoviles')])
        btn_autos.pack(fill="x", padx=50, pady=10)

        btn_motos = ttk.Button(selection_window, text="🏍️ Motocicletas", style="Button.TButton",
                              command=lambda: [selection_window.destroy(), 
                                             self.show_vehicle_catalog_empleado('motocicletas')])
        btn_motos.pack(fill="x", padx=50, pady=10)

        btn_camiones = ttk.Button(selection_window, text="🚛 Camiones", style="Button.TButton",
                                 command=lambda: [selection_window.destroy(), 
                                                self.show_vehicle_catalog_empleado('camiones')])
        btn_camiones.pack(fill="x", padx=50, pady=10)

        btn_cancel = ttk.Button(selection_window, text="Cancelar", style="Button.TButton",
                               command=selection_window.destroy)
        btn_cancel.pack(fill="x", padx=50, pady=20)

    def show_vehicle_catalog_empleado(self, vehicle_type):
        """Mostrar catálogo de vehículos para empleado (con botones de venta)"""
        # Reutilizar el método existente pero marcando como modo empleado
        original_user_type = self.user_type
        self.user_type = "empleado"  # Temporalmente para mostrar botones correctos
        self.show_vehicle_catalog(vehicle_type)
        self.user_type = original_user_type  # Restaurar tipo de usuario original

    def show_clients_list(self):
        """Mostrar lista de clientes registrados"""
        self.clear_content()
        
        # Contenedor principal
        main_container = ttk.Frame(self.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.show_empleado_menu)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text="👥 Lista de Clientes Registrados", 
                             font=(self.font_family, 24, "bold"), foreground=self.text_color)
        title_lbl.pack(side="left", padx=(20, 0))

        try:
            df_clientes = pd.read_csv(self.csv_files['clientes_auth'])
            
            if df_clientes.empty:
                no_clients_lbl = ttk.Label(main_container, 
                                          text="No hay clientes registrados.",
                                          font=(self.font_family, 16), foreground=self.gray_text)
                no_clients_lbl.pack(pady=50)
                return

            # Crear tabla de clientes
            table_frame = ttk.Frame(main_container)
            table_frame.pack(fill="both", expand=True)

            columns = ("ID", "Nombre", "Apellido", "Balance")
            clients_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)

            # Configurar columnas
            clients_tree.heading("ID", text="ID")
            clients_tree.heading("Nombre", text="Nombre")
            clients_tree.heading("Apellido", text="Apellido")
            clients_tree.heading("Balance", text="Balance")

            clients_tree.column("ID", width=80)
            clients_tree.column("Nombre", width=150)
            clients_tree.column("Apellido", width=150)
            clients_tree.column("Balance", width=120)

            # Scrollbar
            scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=clients_tree.yview)
            clients_tree.configure(yscrollcommand=scrollbar.set)

            clients_tree.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

            # Cargar datos
            for _, cliente in df_clientes.iterrows():
                clients_tree.insert("", "end", values=(
                    cliente['ID'],
                    cliente['Nombre'],
                    cliente['Apellido'],
                    f"${cliente['Balance']:,.2f}"
                ))

            # Información adicional
            info_frame = ttk.Frame(main_container, padding=15, relief="raised", borderwidth=2)
            info_frame.pack(fill="x", pady=(20, 0))
            
            total_clientes = len(df_clientes)
            balance_total = df_clientes['Balance'].sum()
            balance_promedio = df_clientes['Balance'].mean();
            
            info_text = f"📊 Total clientes: {total_clientes} | Balance total: ${balance_total:,.2f} | Promedio: ${balance_promedio:,.2f}"
            ttk.Label(info_frame, text=info_text, font=(self.font_family, 12)).pack()

        except FileNotFoundError:
            error_lbl = ttk.Label(main_container, 
                                 text="Error: No se pudo cargar la lista de clientes.",
                                 font=(self.font_family, 16), foreground="red")
            error_lbl.pack(pady=50)

    def show_employee_sales(self):
        """Mostrar ventas del empleado"""
        if not self.current_user or self.user_type != "empleado":
            messagebox.showerror("Error", "Debe estar logueado como empleado.")
            return

        self.clear_content()
        
        # Contenedor principal
        main_container = ttk.Frame(self.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.show_empleado_menu)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text="📊 Mis Ventas", 
                             font=(self.font_family, 24, "bold"), foreground=self.text_color)
        title_lbl.pack(side="left", padx=(20, 0))

        try:
            df_transacciones = pd.read_csv(self.csv_files['transacciones'])
            
            # Filtrar ventas del empleado actual
            mis_ventas = df_transacciones[
                (df_transacciones['ID_Empleado'] == self.current_user['id']) &
                (df_transacciones['Tipo'] == 'venta')
            ]
            
            if mis_ventas.empty:
                no_sales_lbl = ttk.Label(main_container, 
                                        text="No tiene ventas registradas.",
                                        font=(self.font_family, 16), foreground=self.gray_text)
                no_sales_lbl.pack(pady=50)
                return

            # Resumen de ventas
            total_ventas = len(mis_ventas)
            monto_total = mis_ventas['Monto'].sum()
            comisiones_totales = mis_ventas['Comision_Empleado'].sum()
            venta_promedio = mis_ventas['Monto'].mean()

            summary_frame = ttk.Frame(main_container, style="TFrame", padding=20, relief="raised", borderwidth=2)
            summary_frame.pack(fill="x", pady=(0, 20))
            
            # Grid de métricas
            summary_frame.columnconfigure(0, weight=1)
            summary_frame.columnconfigure(1, weight=1)
            summary_frame.columnconfigure(2, weight=1)
            summary_frame.columnconfigure(3, weight=1)
            
            # Tarjetas de métricas
            self.create_employee_metric_card(summary_frame, "📊 Total Ventas", str(total_ventas), 0, 0)
            self.create_employee_metric_card(summary_frame, "💰 Monto Total", f"${monto_total:,.2f}", 0, 1)
            self.create_employee_metric_card(summary_frame, "💼 Comisiones", f"${comisiones_totales:,.2f}", 0, 2)
            self.create_employee_metric_card(summary_frame, "📈 Venta Promedio", f"${venta_promedio:,.2f}", 0, 3)

            # Tabla de ventas
            table_frame = ttk.Frame(main_container)
            table_frame.pack(fill="both", expand=True)

            columns = ("ID", "Fecha", "Vehículo", "Cliente", "Monto", "Comisión")
            sales_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)

            # Configurar columnas
            for col in columns:
                sales_tree.heading(col, text=col)
                if col in ["Monto", "Comisión"]:
                    sales_tree.column(col, width=100, anchor="e")
                elif col == "Fecha":
                    sales_tree.column(col, width=100)
                else:
                    sales_tree.column(col, width=120)

            # Scrollbar
            scrollbar_sales = ttk.Scrollbar(table_frame, orient="vertical", command=sales_tree.yview)
            sales_tree.configure(yscrollcommand=scrollbar_sales.set)

            sales_tree.pack(side="left", fill="both", expand=True)
            scrollbar_sales.pack(side="right", fill="y")

            # Cargar datos de ventas
            for _, venta in mis_ventas.iterrows():
                # Obtener información del vehículo
                vehicle_info = self.get_vehicle_info(venta['ID_Vehiculo'], venta['Tipo_Vehiculo'])
                
                # Obtener información del cliente
                client_info = self.get_client_info_for_transaction(venta['ID_Cliente'])
                
                sales_tree.insert("", "end", values=(
                    venta['ID_Transaccion'],
                    venta['Fecha'][:10],
                    vehicle_info,
                    client_info,
                    f"${venta['Monto']:,.2f}",
                    f"${venta['Comision_Empleado']:,.2f}"
                ))

        except FileNotFoundError:
            error_lbl = ttk.Label(main_container, 
                                 text="No hay datos de transacciones disponibles.",
                                 font=(self.font_family, 16), foreground=self.gray_text)
            error_lbl.pack(pady=50)

    def create_employee_metric_card(self, parent, title, value, row, col):
        """Crear tarjeta de métrica para empleado"""
        card = ttk.Frame(parent, padding=10, relief="raised", borderwidth=1)
        card.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
        
        ttk.Label(card, text=title, font=(self.font_family, 10, "bold"), 
                 foreground=self.gray_text).pack()
        ttk.Label(card, text=value, font=(self.font_family, 14, "bold"), 
                 foreground=self.accent_color).pack(pady=(5, 0))

    def get_client_info_for_transaction(self, client_id):
        """Obtener información del cliente para la transacción"""
        try:
            df = pd.read_csv(self.csv_files['clientes_auth'])
            client = df[df['ID'] == client_id]
            if not client.empty:
                row = client.iloc[0]
                return f"{row['Nombre']} {row['Apellido']}"
            return f"ID: {client_id}"
        except:
            return f"ID: {client_id}"

    # Métodos para administrador
    def show_admin_vehicles(self):
        """Mostrar administración de vehículos"""
        if self.admin_modules:
            self.admin_modules.show_admin_vehicles()
        else:
            messagebox.showerror("Error", "Módulos de administrador no disponibles.")

    def show_admin_clients(self):
        """Mostrar administración de clientes"""
        if self.admin_modules:
            self.admin_modules.show_admin_clients()
        else:
            messagebox.showinfo("Funcionalidad en Desarrollo", 
                               "La administración de clientes estará disponible próximamente.")

    def show_admin_employees(self):
        """Mostrar administración de empleados"""
        if self.admin_modules:
            self.admin_modules.show_admin_employees()
        else:
            messagebox.showinfo("Funcionalidad en Desarrollo", 
                               "La administración de empleados estará disponible próximamente.")

    def show_admin_dashboard(self):
        """Mostrar dashboard financiero del administrador"""
        if self.admin_modules and MATPLOTLIB_AVAILABLE:
            self.admin_modules.show_admin_dashboard()
        elif not MATPLOTLIB_AVAILABLE:
            messagebox.showerror("Error", 
                               "Matplotlib no está disponible. Instale matplotlib para usar el dashboard:\n\n"
                               "pip install matplotlib")
        else:
            messagebox.showerror("Error", "Módulos de administrador no disponibles.")

    def logout(self):
        """Cerrar sesión del usuario actual"""
        self.current_user = None
        self.user_type = None
        self.cliente_mode = False
        self.show_landing_page()

    def show_inventory_management(self):
        """Mostrar gestión de inventario para empleados"""
        messagebox.showinfo("Gestión de Inventario", "Funcionalidad en desarrollo.")

    def show_sales_report(self):
        """Mostrar reporte de ventas para empleados"""
        messagebox.showinfo("Reporte de Ventas", "Funcionalidad en desarrollo.")

    def show_cliente_panel(self, cliente_id):
        self.clear_content()
        
        frame = ttk.Frame(self.content_frame, padding=24)
        frame.pack(pady=20)

        ttk.Label(frame, text="👤 Panel del Cliente", font=(self.font_family, 24, "bold"), 
                 foreground=self.text_color).pack(pady=(0, 20))

        # Botón para buscar y comprar vehículos
        ttk.Button(frame, text="🚗 Buscar y Comprar Vehículos", style="Button.TButton",
                   command=self.show_vehicle_type_selection_cliente).pack(fill="x", pady=10)

        # Botón para ver historial de compras
        ttk.Button(frame, text="📜 Mi Historial de Compras", 
                   command=self.show_purchase_history).pack(fill="x", pady=10)

        # Botón para ver historial de transacciones
        ttk.Button(frame, text="📋 Mi Historial de Transacciones", 
                   command=lambda: self.show_historial_transacciones(cliente_id)).pack(pady=10)

        # Mostrar balance actual
        balance_frame = ttk.Frame(frame, style="TFrame", padding=10, relief="sunken")
        balance_frame.pack(fill="x", pady=15)

        ttk.Label(balance_frame, text="💰 Balance Actual:", 
                 font=(self.font_family, 14, "bold")).pack(anchor="w")
        ttk.Label(balance_frame, text=f"${self.current_user['balance']:,.2f}", 
                 font=(self.font_family, 18, "bold"), foreground=self.accent_color).pack(anchor="w")

        # Botón de cerrar sesión
        ttk.Button(frame, text="Cerrar Sesión", style="Button.TButton",
                   command=self.logout).pack(pady=10)

    def show_historial_transacciones(self, cliente_id):
        """Muestra el historial de transacciones del cliente"""
        self.clear_content()
        
        try:
            # Cargar CSV de transacciones
            df_transacciones = pd.read_csv(self.csv_files['transacciones'])
            
            # Filtrar solo las transacciones del cliente actual
            df_historico = df_transacciones[df_transacciones['ID_Cliente'] == cliente_id]
            
            if df_historico.empty:
                messagebox.showinfo("Info", "No hay transacciones registradas.")
                self.show_cliente_panel(cliente_id)
                return
            
            # Crear Treeview para mostrar los datos
            frame = ttk.Frame(self.content_frame)
            frame.pack(fill="both", expand=True, padx=20, pady=20)
            
            columns = ("Fecha", "Tipo", "ID_Vehiculo", "Tipo_Vehiculo", "Monto", "Comision_Empleado")
            tree = ttk.Treeview(frame, columns=columns, show="headings")
            
            # Configurar columnas
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=150, anchor="center")
            
            # Insertar datos
            for _, row in df_historico.iterrows():
                tree.insert("", "end", values=(
                    row['Fecha'],
                    row['Tipo'],
                    row['ID_Vehiculo'],
                    row['Tipo_Vehiculo'],
                    f"${row['Monto']:.2f}",
                    f"${row['Comision_Empleado']:.2f}"
                ))
            
            scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            
            tree.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # Botón para volver atrás
            ttk.Button(self.content_frame, text="⬅ Volver", 
                      command=lambda: self.show_cliente_panel(cliente_id)).pack(pady=10)
        
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar el historial: {str(e)}")
            self.show_cliente_panel(cliente_id)
        


def populate_demo_inventario(inventario):
    """Función mantenida para compatibilidad"""
    pass


if __name__ == "__main__":
    from models.inventario import Inventario

    inventario = Inventario()
    populate_demo_inventario(inventario)

    app = ChileAutosApp(inventario)
    app.mainloop()