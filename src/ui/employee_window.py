"""
Ventana específica para empleados
"""

import tkinter as tk
from tkinter import ttk, messagebox

class EmployeeWindow:
    """Ventana específica para empleados"""
    
    def __init__(self, parent, data_manager, config):
        """
        Inicializa la ventana de empleado
        
        Args:
            parent: Widget padre
            data_manager: Gestor de datos
            config: Configuración de la aplicación
        """
        self.parent = parent
        self.data_manager = data_manager
        self.config = config
        self.concesionaria = data_manager.get_concesionaria()
        self.usuario = self.concesionaria.get_usuario_actual()
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame principal
        self.main_frame = tk.Frame(self.parent, bg=self.config.get_color("background"))
        self.main_frame.pack(expand=True, fill="both")
        
        # Notebook para pestañas específicas
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(expand=True, fill="both")
        
        # Pestaña de historial de ventas
        self.sales_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.sales_frame, text="Mis Ventas")
        
        # Pestaña de clientes
        self.clients_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.clients_frame, text="Clientes")
        
        # Inicializar contenido
        self.setup_sales_tab()
        self.setup_clients_tab()
    
    def setup_sales_tab(self):
        """Configura la pestaña del historial de ventas"""
        # Frame principal de ventas
        sales_main = tk.Frame(self.sales_frame, bg=self.config.get_color("background"))
        sales_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        title_label = tk.Label(
            sales_main,
            text="Mi Historial de Ventas",
            font=self.config.get_font("title"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(pady=(0, 20))
        
        # Frame para filtros
        filters_frame = tk.LabelFrame(
            sales_main,
            text="Filtros",
            font=self.config.get_font("subtitle"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        filters_frame.pack(fill="x", pady=(0, 20))
        
        # Filtros básicos
        filters_content = tk.Frame(filters_frame, bg=self.config.get_color("background"))
        filters_content.pack(fill="x", padx=10, pady=10)
        
        # Filtro por tipo de vehículo
        tk.Label(filters_content, text="Tipo de vehículo:", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.sales_tipo_var = tk.StringVar()
        self.sales_tipo_combo = ttk.Combobox(filters_content, textvariable=self.sales_tipo_var, 
                                            width=15, values=["", "automovil", "motocicleta", "camion"])
        self.sales_tipo_combo.pack(side="left", padx=(0, 20))
        
        # Filtro por fecha
        tk.Label(filters_content, text="Fecha desde:", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.sales_fecha_desde_var = tk.StringVar()
        self.sales_fecha_desde_entry = ttk.Entry(filters_content, textvariable=self.sales_fecha_desde_var, width=12)
        self.sales_fecha_desde_entry.pack(side="left", padx=(0, 10))
        
        tk.Label(filters_content, text="Fecha hasta:", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.sales_fecha_hasta_var = tk.StringVar()
        self.sales_fecha_hasta_entry = ttk.Entry(filters_content, textvariable=self.sales_fecha_hasta_var, width=12)
        self.sales_fecha_hasta_entry.pack(side="left", padx=(0, 20))
        
        # Botones de filtros
        apply_sales_button = tk.Button(
            filters_content,
            text="Aplicar Filtros",
            font=self.config.get_font("small"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("primary"),
            relief="flat",
            command=self.apply_sales_filters
        )
        apply_sales_button.pack(side="left", padx=(0, 10))
        
        clear_sales_button = tk.Button(
            filters_content,
            text="Limpiar Filtros",
            font=self.config.get_font("small"),
            fg=self.config.get_color("text"),
            bg=self.config.get_color("gray"),
            relief="flat",
            command=self.clear_sales_filters
        )
        clear_sales_button.pack(side="left")
        
        # Tabla de ventas
        self.setup_sales_table(sales_main)
        
        # Cargar datos iniciales
        self.load_sales()
    
    def setup_sales_table(self, parent):
        """Configura la tabla de ventas"""
        # Frame para la tabla
        table_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        table_frame.pack(expand=True, fill="both")
        
        # Crear Treeview
        columns = ("Fecha", "Cliente", "Vehículo", "Tipo", "Monto", "Comisión", "ID Transacción")
        self.sales_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Configurar columnas
        for col in columns:
            self.sales_tree.heading(col, text=col)
            self.sales_tree.column(col, width=120, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.sales_tree.yview)
        self.sales_tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.sales_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def load_sales(self):
        """Carga el historial de ventas del empleado"""
        # Limpiar tabla
        for item in self.sales_tree.get_children():
            self.sales_tree.delete(item)
        
        # Obtener transacciones del empleado
        transacciones = self.concesionaria.get_transacciones_empleado(self.usuario.id_persona)
        
        # Insertar en tabla
        for transaccion in transacciones:
            # Obtener información del cliente
            cliente = self.concesionaria.clientes.get(transaccion.id_cliente)
            cliente_info = cliente.nombre_completo if cliente else "N/A"
            
            # Obtener información del vehículo
            vehiculo = self.concesionaria.vehiculos.get(transaccion.id_vehiculo)
            vehiculo_info = vehiculo.descripcion_completa if vehiculo else "N/A"
            
            self.sales_tree.insert("", "end", values=(
                transaccion.fecha_formateada,
                cliente_info,
                vehiculo_info,
                transaccion.tipo_vehiculo.title(),
                transaccion.monto_formateado,
                transaccion.comision_formateada,
                transaccion.id_transaccion
            ))
    
    def apply_sales_filters(self):
        """Aplica filtros a las ventas"""
        filtros = {}
        
        if self.sales_tipo_var.get():
            filtros['tipo_vehiculo'] = self.sales_tipo_var.get()
        if self.sales_fecha_desde_var.get():
            filtros['fecha_desde'] = self.sales_fecha_desde_var.get()
        if self.sales_fecha_hasta_var.get():
            filtros['fecha_hasta'] = self.sales_fecha_hasta_var.get()
        
        # Filtrar transacciones
        transacciones = self.concesionaria.get_transacciones_filtradas(filtros)
        
        # Filtrar solo las del empleado actual
        transacciones_empleado = [t for t in transacciones if t.id_empleado == self.usuario.id_persona]
        
        # Actualizar tabla
        for item in self.sales_tree.get_children():
            self.sales_tree.delete(item)
        
        for transaccion in transacciones_empleado:
            cliente = self.concesionaria.clientes.get(transaccion.id_cliente)
            cliente_info = cliente.nombre_completo if cliente else "N/A"
            
            vehiculo = self.concesionaria.vehiculos.get(transaccion.id_vehiculo)
            vehiculo_info = vehiculo.descripcion_completa if vehiculo else "N/A"
            
            self.sales_tree.insert("", "end", values=(
                transaccion.fecha_formateada,
                cliente_info,
                vehiculo_info,
                transaccion.tipo_vehiculo.title(),
                transaccion.monto_formateado,
                transaccion.comision_formateada,
                transaccion.id_transaccion
            ))
    
    def clear_sales_filters(self):
        """Limpia los filtros de ventas"""
        self.sales_tipo_var.set("")
        self.sales_fecha_desde_var.set("")
        self.sales_fecha_hasta_var.set("")
        self.load_sales()
    
    def setup_clients_tab(self):
        """Configura la pestaña de clientes"""
        # Frame principal de clientes
        clients_main = tk.Frame(self.clients_frame, bg=self.config.get_color("background"))
        clients_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        title_label = tk.Label(
            clients_main,
            text="Consulta de Clientes",
            font=self.config.get_font("title"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(pady=(0, 20))
        
        # Frame para búsqueda
        search_frame = tk.LabelFrame(
            clients_main,
            text="Búsqueda",
            font=self.config.get_font("subtitle"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        search_frame.pack(fill="x", pady=(0, 20))
        
        # Búsqueda
        search_content = tk.Frame(search_frame, bg=self.config.get_color("background"))
        search_content.pack(fill="x", padx=10, pady=10)
        
        tk.Label(search_content, text="Buscar cliente:", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.client_search_var = tk.StringVar()
        self.client_search_entry = ttk.Entry(search_content, textvariable=self.client_search_var, width=30)
        self.client_search_entry.pack(side="left", padx=(0, 10))
        self.client_search_entry.bind('<KeyRelease>', self.on_client_search)
        
        # Botón de búsqueda
        search_button = tk.Button(
            search_content,
            text="Buscar",
            font=self.config.get_font("small"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("secondary"),
            relief="flat",
            command=self.on_client_search
        )
        search_button.pack(side="left")
        
        # Tabla de clientes
        self.setup_clients_table(clients_main)
        
        # Cargar datos iniciales
        self.load_clients()
    
    def setup_clients_table(self, parent):
        """Configura la tabla de clientes"""
        # Frame para la tabla
        table_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        table_frame.pack(expand=True, fill="both")
        
        # Crear Treeview
        columns = ("ID", "Nombre", "Apellido", "Email", "Teléfono", "Dirección")
        self.clients_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Configurar columnas
        for col in columns:
            self.clients_tree.heading(col, text=col)
            self.clients_tree.column(col, width=120, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.clients_tree.yview)
        self.clients_tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.clients_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def load_clients(self):
        """Carga la lista de clientes"""
        # Limpiar tabla
        for item in self.clients_tree.get_children():
            self.clients_tree.delete(item)
        
        # Obtener clientes
        clientes = list(self.concesionaria.clientes.values())
        
        # Insertar en tabla
        for cliente in clientes:
            self.clients_tree.insert("", "end", values=(
                cliente.id_persona,
                cliente.nombre,
                cliente.apellido,
                cliente.email,
                cliente.telefono,
                cliente.direccion
            ))
    
    def on_client_search(self, event=None):
        """Maneja la búsqueda de clientes"""
        termino = self.client_search_var.get().strip().lower()
        
        # Limpiar tabla
        for item in self.clients_tree.get_children():
            self.clients_tree.delete(item)
        
        # Filtrar clientes
        clientes = list(self.concesionaria.clientes.values())
        if termino:
            clientes = [c for c in clientes if 
                       termino in c.nombre.lower() or 
                       termino in c.apellido.lower() or 
                       termino in c.email.lower() or
                       termino in c.id_persona.lower()]
        
        # Insertar en tabla
        for cliente in clientes:
            self.clients_tree.insert("", "end", values=(
                cliente.id_persona,
                cliente.nombre,
                cliente.apellido,
                cliente.email,
                cliente.telefono,
                cliente.direccion
            )) 