"""
Ventana específica para clientes
"""

import tkinter as tk
from tkinter import ttk, messagebox

class ClientWindow:
    """Ventana específica para clientes"""
    
    def __init__(self, parent, data_manager, config):
        """
        Inicializa la ventana de cliente
        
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
        
        # Configurar pestaña de historial
        self.setup_history_tab()
    
    def setup_history_tab(self):
        """Configura la pestaña del historial"""
        # Frame principal del historial
        history_main = tk.Frame(self.main_frame, bg=self.config.get_color("background"))
        history_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        title_label = tk.Label(
            history_main,
            text="Mi Historial de Compras",
            font=self.config.get_font("title"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(pady=(0, 20))
        
        # Frame para filtros
        filters_frame = tk.LabelFrame(
            history_main,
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
        self.history_tipo_var = tk.StringVar()
        self.history_tipo_combo = ttk.Combobox(filters_content, textvariable=self.history_tipo_var, 
                                              width=15, values=["", "automovil", "motocicleta", "camion"])
        self.history_tipo_combo.pack(side="left", padx=(0, 20))
        
        # Filtro por fecha
        tk.Label(filters_content, text="Fecha desde:", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.history_fecha_desde_var = tk.StringVar()
        self.history_fecha_desde_entry = ttk.Entry(filters_content, textvariable=self.history_fecha_desde_var, width=12)
        self.history_fecha_desde_entry.pack(side="left", padx=(0, 10))
        
        tk.Label(filters_content, text="Fecha hasta:", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.history_fecha_hasta_var = tk.StringVar()
        self.history_fecha_hasta_entry = ttk.Entry(filters_content, textvariable=self.history_fecha_hasta_var, width=12)
        self.history_fecha_hasta_entry.pack(side="left", padx=(0, 20))
        
        # Botones de filtros
        apply_history_button = tk.Button(
            filters_content,
            text="Aplicar Filtros",
            font=self.config.get_font("small"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("primary"),
            relief="flat",
            command=self.apply_history_filters
        )
        apply_history_button.pack(side="left", padx=(0, 10))
        
        clear_history_button = tk.Button(
            filters_content,
            text="Limpiar Filtros",
            font=self.config.get_font("small"),
            fg=self.config.get_color("text"),
            bg=self.config.get_color("gray"),
            relief="flat",
            command=self.clear_history_filters
        )
        clear_history_button.pack(side="left")
        
        # Tabla de historial
        self.setup_history_table(history_main)
        
        # Cargar datos iniciales
        self.load_history()
    
    def setup_history_table(self, parent):
        """Configura la tabla del historial"""
        # Frame para la tabla
        table_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        table_frame.pack(expand=True, fill="both")
        
        # Crear Treeview
        columns = ("Fecha", "Vehículo", "Tipo", "Precio", "ID Transacción")
        self.history_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Configurar columnas
        for col in columns:
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=150, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.history_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def load_history(self):
        """Carga el historial de compras del cliente"""
        # Limpiar tabla
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        # Obtener transacciones del cliente
        transacciones = self.concesionaria.get_transacciones_cliente(self.usuario.id_persona)
        
        # Insertar en tabla
        for transaccion in transacciones:
            # Obtener información del vehículo
            vehiculo = self.concesionaria.vehiculos.get(transaccion.id_vehiculo)
            vehiculo_info = vehiculo.descripcion_completa if vehiculo else "N/A"
            
            self.history_tree.insert("", "end", values=(
                transaccion.fecha_formateada,
                vehiculo_info,
                transaccion.tipo_vehiculo.title(),
                transaccion.monto_formateado,
                transaccion.id_transaccion
            ))
    
    def apply_history_filters(self):
        """Aplica filtros al historial"""
        filtros = {}
        
        if self.history_tipo_var.get():
            filtros['tipo_vehiculo'] = self.history_tipo_var.get()
        if self.history_fecha_desde_var.get():
            filtros['fecha_desde'] = self.history_fecha_desde_var.get()
        if self.history_fecha_hasta_var.get():
            filtros['fecha_hasta'] = self.history_fecha_hasta_var.get()
        
        # Filtrar transacciones
        transacciones = self.concesionaria.get_transacciones_filtradas(filtros)
        
        # Filtrar solo las del cliente actual
        transacciones_cliente = [t for t in transacciones if t.id_cliente == self.usuario.id_persona]
        
        # Actualizar tabla
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        for transaccion in transacciones_cliente:
            vehiculo = self.concesionaria.vehiculos.get(transaccion.id_vehiculo)
            vehiculo_info = vehiculo.descripcion_completa if vehiculo else "N/A"
            
            self.history_tree.insert("", "end", values=(
                transaccion.fecha_formateada,
                vehiculo_info,
                transaccion.tipo_vehiculo.title(),
                transaccion.monto_formateado,
                transaccion.id_transaccion
            ))
    
    def clear_history_filters(self):
        """Limpia los filtros del historial"""
        self.history_tipo_var.set("")
        self.history_fecha_desde_var.set("")
        self.history_fecha_hasta_var.set("")
        self.load_history() 