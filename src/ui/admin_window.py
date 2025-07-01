"""
Ventana específica para administradores con dashboard completo
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.dates as mdates
from datetime import datetime, timedelta

class AdminWindow:
    """Ventana específica para administradores"""
    
    def __init__(self, parent, data_manager, config):
        """
        Inicializa la ventana de administrador
        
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
        
        # Notebook para pestañas del dashboard
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(expand=True, fill="both")
        
        # Pestañas del dashboard
        self.setup_dashboard_tabs()
    
    def setup_dashboard_tabs(self):
        """Configura las pestañas del dashboard"""
        # Pestaña 1: Resumen General
        self.summary_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.summary_frame, text="Resumen General")
        self.setup_summary_tab()
        
        # Pestaña 2: KPIs y Estadísticas
        self.kpis_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.kpis_frame, text="KPIs y Estadísticas")
        self.setup_kpis_tab()
        
        # Pestaña 3: Gráficos
        self.charts_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.charts_frame, text="Gráficos")
        self.setup_charts_tab()
        
        # Pestaña 4: Query by Example
        self.query_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.query_frame, text="Query by Example")
        self.setup_query_tab()
    
    def setup_summary_tab(self):
        """Configura la pestaña de resumen general"""
        # Frame principal
        summary_main = tk.Frame(self.summary_frame, bg=self.config.get_color("background"))
        summary_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        title_label = tk.Label(
            summary_main,
            text="Resumen General de la Concesionaria",
            font=self.config.get_font("title"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(pady=(0, 20))
        
        # Métricas principales
        self.setup_summary_metrics(summary_main)
        
        # Tabla de transacciones recientes
        self.setup_recent_transactions(summary_main)
    
    def setup_summary_metrics(self, parent):
        """Configura las métricas principales"""
        metrics_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        metrics_frame.pack(fill="x", pady=(0, 20))
        
        # Obtener estadísticas
        stats = self.concesionaria.get_estadisticas_generales()
        
        # Crear tarjetas de métricas
        metrics = [
            ("Total Vehículos", stats['total_vehiculos'], "primary"),
            ("Disponibles", stats['vehiculos_disponibles'], "success"),
            ("Vendidos", stats['vehiculos_vendidos'], "warning"),
            ("Total Ventas", f"${stats['total_ventas']:,.0f}", "success"),
            ("Total Comisiones", f"${stats['total_comisiones']:,.0f}", "secondary"),
            ("Total Transacciones", stats['total_transacciones'], "primary")
        ]
        
        for i, (label, value, color) in enumerate(metrics):
            card = tk.Frame(metrics_frame, bg=self.config.get_color("white"), relief="solid", bd=1)
            card.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
            
            tk.Label(
                card,
                text=label,
                font=self.config.get_font("small"),
                fg=self.config.get_color("text_light"),
                bg=self.config.get_color("white")
            ).pack(pady=(10, 5))
            
            tk.Label(
                card,
                text=str(value),
                font=self.config.get_font("title"),
                fg=self.config.get_color(color),
                bg=self.config.get_color("white")
            ).pack(pady=(0, 10))
        
        # Configurar grid
        for i in range(6):
            metrics_frame.grid_columnconfigure(i, weight=1)
    
    def setup_recent_transactions(self, parent):
        """Configura la tabla de transacciones recientes"""
        # Frame para la tabla
        table_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        table_frame.pack(expand=True, fill="both")
        
        # Título de la tabla
        tk.Label(
            table_frame,
            text="Transacciones Recientes",
            font=self.config.get_font("subtitle"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        ).pack(anchor="w", pady=(0, 10))
        
        # Crear Treeview
        columns = ("Fecha", "Tipo", "Cliente", "Empleado", "Vehículo", "Monto")
        self.recent_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)
        
        # Configurar columnas
        for col in columns:
            self.recent_tree.heading(col, text=col)
            self.recent_tree.column(col, width=150, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.recent_tree.yview)
        self.recent_tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.recent_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Cargar datos
        self.load_recent_transactions()
    
    def load_recent_transactions(self):
        """Carga las transacciones recientes"""
        # Limpiar tabla
        for item in self.recent_tree.get_children():
            self.recent_tree.delete(item)
        
        # Obtener transacciones (últimas 20)
        transacciones = sorted(self.concesionaria.transacciones, key=lambda x: x.fecha, reverse=True)[:20]
        
        # Insertar en tabla
        for transaccion in transacciones:
            # Obtener información del cliente
            cliente = self.concesionaria.clientes.get(transaccion.id_cliente)
            cliente_info = cliente.nombre_completo if cliente else "N/A"
            
            # Obtener información del empleado
            empleado = self.concesionaria.empleados.get(transaccion.id_empleado) if transaccion.id_empleado else None
            empleado_info = empleado.nombre_completo if empleado else "N/A"
            
            # Obtener información del vehículo
            vehiculo = self.concesionaria.vehiculos.get(transaccion.id_vehiculo)
            vehiculo_info = vehiculo.descripcion_completa if vehiculo else "N/A"
            
            self.recent_tree.insert("", "end", values=(
                transaccion.fecha_formateada,
                transaccion.tipo.title(),
                cliente_info,
                empleado_info,
                vehiculo_info,
                transaccion.monto_formateado
            ))
    
    def setup_kpis_tab(self):
        """Configura la pestaña de KPIs y estadísticas"""
        # Frame principal
        kpis_main = tk.Frame(self.kpis_frame, bg=self.config.get_color("background"))
        kpis_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        title_label = tk.Label(
            kpis_main,
            text="Indicadores Clave de Rendimiento (KPIs)",
            font=self.config.get_font("title"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(pady=(0, 20))
        
        # KPIs principales
        self.setup_kpi_cards(kpis_main)
        
        # Estadísticas detalladas
        self.setup_detailed_stats(kpis_main)
    
    def setup_kpi_cards(self, parent):
        """Configura las tarjetas de KPIs"""
        kpis_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        kpis_frame.pack(fill="x", pady=(0, 20))
        
        # Calcular KPIs
        stats = self.concesionaria.get_estadisticas_generales()
        total_vehiculos = stats['total_vehiculos']
        vehiculos_vendidos = stats['vehiculos_vendidos']
        total_ventas = stats['total_ventas']
        total_comisiones = stats['total_comisiones']
        
        # KPIs calculados
        tasa_venta = (vehiculos_vendidos / total_vehiculos * 100) if total_vehiculos > 0 else 0
        ticket_promedio = (total_ventas / len(self.concesionaria.transacciones)) if self.concesionaria.transacciones else 0
        comision_promedio = (total_comisiones / len(self.concesionaria.transacciones)) if self.concesionaria.transacciones else 0
        
        kpis = [
            ("Tasa de Venta", f"{tasa_venta:.1f}%", "success"),
            ("Ticket Promedio", f"${ticket_promedio:,.0f}", "primary"),
            ("Comisión Promedio", f"${comision_promedio:,.0f}", "secondary"),
            ("Vehículos por Tipo", "Ver detalle", "info")
        ]
        
        for i, (label, value, color) in enumerate(kpis):
            card = tk.Frame(kpis_frame, bg=self.config.get_color("white"), relief="solid", bd=1)
            card.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
            
            tk.Label(
                card,
                text=label,
                font=self.config.get_font("small"),
                fg=self.config.get_color("text_light"),
                bg=self.config.get_color("white")
            ).pack(pady=(10, 5))
            
            tk.Label(
                card,
                text=str(value),
                font=self.config.get_font("title"),
                fg=self.config.get_color(color),
                bg=self.config.get_color("white")
            ).pack(pady=(0, 10))
        
        # Configurar grid
        for i in range(4):
            kpis_frame.grid_columnconfigure(i, weight=1)
    
    def setup_detailed_stats(self, parent):
        """Configura estadísticas detalladas"""
        # Frame para estadísticas
        stats_frame = tk.LabelFrame(
            parent,
            text="Estadísticas Detalladas",
            font=self.config.get_font("subtitle"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        stats_frame.pack(fill="both", expand=True)
        
        # Notebook para diferentes tipos de estadísticas
        stats_notebook = ttk.Notebook(stats_frame)
        stats_notebook.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Pestaña de vehículos por tipo
        vehicles_frame = tk.Frame(stats_notebook, bg=self.config.get_color("background"))
        stats_notebook.add(vehicles_frame, text="Vehículos por Tipo")
        self.setup_vehicles_by_type(vehicles_frame)
        
        # Pestaña de ventas por empleado
        sales_frame = tk.Frame(stats_notebook, bg=self.config.get_color("background"))
        stats_notebook.add(sales_frame, text="Ventas por Empleado")
        self.setup_sales_by_employee(sales_frame)
    
    def setup_vehicles_by_type(self, parent):
        """Configura estadísticas de vehículos por tipo"""
        # Crear Treeview
        columns = ("Tipo", "Total", "Disponibles", "Vendidos", "Porcentaje")
        self.vehicles_tree = ttk.Treeview(parent, columns=columns, show="headings", height=10)
        
        # Configurar columnas
        for col in columns:
            self.vehicles_tree.heading(col, text=col)
            self.vehicles_tree.column(col, width=120, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=self.vehicles_tree.yview)
        self.vehicles_tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.vehicles_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Cargar datos
        self.load_vehicles_by_type()
    
    def load_vehicles_by_type(self):
        """Carga estadísticas de vehículos por tipo"""
        # Limpiar tabla
        for item in self.vehicles_tree.get_children():
            self.vehicles_tree.delete(item)
        
        # Obtener estadísticas por tipo
        tipos_stats = self.concesionaria.get_vehiculos_por_tipo()
        total_vehiculos = len(self.concesionaria.vehiculos)
        
        for tipo, cantidad in tipos_stats.items():
            # Calcular disponibles y vendidos
            disponibles = len([v for v in self.concesionaria.vehiculos.values() 
                             if v.get_tipo_vehiculo() == tipo and v.estado == "disponible"])
            vendidos = cantidad - disponibles
            porcentaje = (cantidad / total_vehiculos * 100) if total_vehiculos > 0 else 0
            
            self.vehicles_tree.insert("", "end", values=(
                tipo.title(),
                cantidad,
                disponibles,
                vendidos,
                f"{porcentaje:.1f}%"
            ))
    
    def setup_sales_by_employee(self, parent):
        """Configura estadísticas de ventas por empleado"""
        # Crear Treeview
        columns = ("Empleado", "Ventas", "Total Ventas", "Comisión Total", "Promedio por Venta")
        self.sales_tree = ttk.Treeview(parent, columns=columns, show="headings", height=10)
        
        # Configurar columnas
        for col in columns:
            self.sales_tree.heading(col, text=col)
            self.sales_tree.column(col, width=120, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=self.sales_tree.yview)
        self.sales_tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.sales_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Cargar datos
        self.load_sales_by_employee()
    
    def load_sales_by_employee(self):
        """Carga estadísticas de ventas por empleado"""
        # Limpiar tabla
        for item in self.sales_tree.get_children():
            self.sales_tree.delete(item)
        
        # Calcular estadísticas por empleado
        for empleado in self.concesionaria.empleados.values():
            ventas_empleado = [t for t in self.concesionaria.transacciones 
                             if t.id_empleado == empleado.id_persona]
            
            if ventas_empleado:
                total_ventas = sum(t.monto for t in ventas_empleado)
                comision_total = sum(t.comision for t in ventas_empleado)
                promedio = total_ventas / len(ventas_empleado)
                
                self.sales_tree.insert("", "end", values=(
                    empleado.nombre_completo,
                    len(ventas_empleado),
                    f"${total_ventas:,.0f}",
                    f"${comision_total:,.0f}",
                    f"${promedio:,.0f}"
                ))
    
    def setup_charts_tab(self):
        """Configura la pestaña de gráficos"""
        # Frame principal
        charts_main = tk.Frame(self.charts_frame, bg=self.config.get_color("background"))
        charts_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        title_label = tk.Label(
            charts_main,
            text="Visualizaciones y Gráficos",
            font=self.config.get_font("title"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(pady=(0, 20))
        
        # Frame para gráficos
        charts_frame = tk.Frame(charts_main, bg=self.config.get_color("background"))
        charts_frame.pack(expand=True, fill="both")
        
        # Crear gráficos
        self.create_charts(charts_frame)
    
    def create_charts(self, parent):
        """Crea los gráficos"""
        # Configurar matplotlib
        plt.style.use('default')
        
        # Frame para gráficos
        charts_container = tk.Frame(parent, bg=self.config.get_color("background"))
        charts_container.pack(expand=True, fill="both")
        
        # Gráfico 1: Ventas por mes
        self.create_sales_chart(charts_container)
        
        # Gráfico 2: Vehículos por tipo
        self.create_vehicles_chart(charts_container)
    
    def create_sales_chart(self, parent):
        """Crea gráfico de ventas por mes"""
        # Frame para el gráfico
        chart_frame = tk.LabelFrame(
            parent,
            text="Ventas por Mes",
            font=self.config.get_font("subtitle"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        chart_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Crear figura
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Obtener datos
        ventas_por_mes = self.concesionaria.get_ventas_por_mes()
        
        if ventas_por_mes:
            meses = list(ventas_por_mes.keys())
            montos = list(ventas_por_mes.values())
            
            # Crear gráfico de barras
            bars = ax.bar(meses, montos, color='#3498db', alpha=0.7)
            ax.set_title('Ventas por Mes', fontsize=14, fontweight='bold')
            ax.set_xlabel('Mes')
            ax.set_ylabel('Monto ($)')
            ax.tick_params(axis='x', rotation=45)
            
            # Agregar valores en las barras
            for bar, monto in zip(bars, montos):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'${monto:,.0f}', ha='center', va='bottom')
        
        # Integrar en Tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill="both")
    
    def create_vehicles_chart(self, parent):
        """Crea gráfico de vehículos por tipo"""
        # Frame para el gráfico
        chart_frame = tk.LabelFrame(
            parent,
            text="Distribución de Vehículos por Tipo",
            font=self.config.get_font("subtitle"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        chart_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Crear figura
        fig, ax = plt.subplots(figsize=(8, 8))
        
        # Obtener datos
        tipos_stats = self.concesionaria.get_vehiculos_por_tipo()
        
        if tipos_stats:
            tipos = [t.title() for t in tipos_stats.keys()]
            cantidades = list(tipos_stats.values())
            colores = ['#e74c3c', '#3498db', '#2ecc71']
            
            # Crear gráfico de pastel
            ax.pie(cantidades, labels=tipos, autopct='%1.1f%%',
                   colors=colores, startangle=90)
            ax.set_title('Distribución de Vehículos', fontsize=14, fontweight='bold')
        
        # Integrar en Tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill="both")
    
    def setup_query_tab(self):
        """Configura la pestaña de Query by Example"""
        # Frame principal
        query_main = tk.Frame(self.query_frame, bg=self.config.get_color("background"))
        query_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        title_label = tk.Label(
            query_main,
            text="Query by Example - Consultas Avanzadas",
            font=self.config.get_font("title"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(pady=(0, 20))
        
        # Frame para filtros avanzados
        self.setup_advanced_filters(query_main)
        
        # Tabla de resultados
        self.setup_query_results(query_main)
    
    def setup_advanced_filters(self, parent):
        """Configura filtros avanzados para consultas"""
        filters_frame = tk.LabelFrame(
            parent,
            text="Filtros Avanzados",
            font=self.config.get_font("subtitle"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        filters_frame.pack(fill="x", pady=(0, 20))
        
        # Frame para filtros
        filters_content = tk.Frame(filters_frame, bg=self.config.get_color("background"))
        filters_content.pack(fill="x", padx=10, pady=10)
        
        # Primera fila
        row1 = tk.Frame(filters_content, bg=self.config.get_color("background"))
        row1.pack(fill="x", pady=(0, 10))
        
        # Tipo de transacción
        tk.Label(row1, text="Tipo:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.query_tipo_var = tk.StringVar()
        self.query_tipo_combo = ttk.Combobox(row1, textvariable=self.query_tipo_var, 
                                            width=15, values=["", "compra", "venta"])
        self.query_tipo_combo.pack(side="left", padx=(0, 20))
        
        # Cliente
        tk.Label(row1, text="Cliente:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.query_cliente_var = tk.StringVar()
        clientes = [""] + [c.nombre_completo for c in self.concesionaria.clientes.values()]
        self.query_cliente_combo = ttk.Combobox(row1, textvariable=self.query_cliente_var, 
                                               width=20, values=clientes)
        self.query_cliente_combo.pack(side="left", padx=(0, 20))
        
        # Empleado
        tk.Label(row1, text="Empleado:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.query_empleado_var = tk.StringVar()
        empleados = [""] + [e.nombre_completo for e in self.concesionaria.empleados.values()]
        self.query_empleado_combo = ttk.Combobox(row1, textvariable=self.query_empleado_var, 
                                                width=20, values=empleados)
        self.query_empleado_combo.pack(side="left")
        
        # Segunda fila
        row2 = tk.Frame(filters_content, bg=self.config.get_color("background"))
        row2.pack(fill="x", pady=(0, 10))
        
        # Fecha desde
        tk.Label(row2, text="Fecha desde:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.query_fecha_desde_var = tk.StringVar()
        self.query_fecha_desde_entry = ttk.Entry(row2, textvariable=self.query_fecha_desde_var, width=12)
        self.query_fecha_desde_entry.pack(side="left", padx=(0, 10))
        
        # Fecha hasta
        tk.Label(row2, text="Fecha hasta:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.query_fecha_hasta_var = tk.StringVar()
        self.query_fecha_hasta_entry = ttk.Entry(row2, textvariable=self.query_fecha_hasta_var, width=12)
        self.query_fecha_hasta_entry.pack(side="left", padx=(0, 20))
        
        # Monto mínimo
        tk.Label(row2, text="Monto min:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.query_monto_min_var = tk.StringVar()
        self.query_monto_min_entry = ttk.Entry(row2, textvariable=self.query_monto_min_var, width=12)
        self.query_monto_min_entry.pack(side="left", padx=(0, 10))
        
        # Monto máximo
        tk.Label(row2, text="Monto max:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.query_monto_max_var = tk.StringVar()
        self.query_monto_max_entry = ttk.Entry(row2, textvariable=self.query_monto_max_var, width=12)
        self.query_monto_max_entry.pack(side="left")
        
        # Botones
        buttons_frame = tk.Frame(filters_content, bg=self.config.get_color("background"))
        buttons_frame.pack(fill="x", pady=(10, 0))
        
        apply_query_button = tk.Button(
            buttons_frame,
            text="Ejecutar Consulta",
            font=self.config.get_font("button"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("primary"),
            relief="flat",
            command=self.execute_query
        )
        apply_query_button.pack(side="left", padx=(0, 10))
        
        clear_query_button = tk.Button(
            buttons_frame,
            text="Limpiar Filtros",
            font=self.config.get_font("button"),
            fg=self.config.get_color("text"),
            bg=self.config.get_color("gray"),
            relief="flat",
            command=self.clear_query_filters
        )
        clear_query_button.pack(side="left")
    
    def setup_query_results(self, parent):
        """Configura la tabla de resultados de consultas"""
        # Frame para la tabla
        table_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        table_frame.pack(expand=True, fill="both")
        
        # Crear Treeview
        columns = ("Fecha", "Tipo", "Cliente", "Empleado", "Vehículo", "Monto", "Comisión")
        self.query_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Configurar columnas
        for col in columns:
            self.query_tree.heading(col, text=col)
            self.query_tree.column(col, width=120, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.query_tree.yview)
        self.query_tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.query_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Cargar datos iniciales
        self.load_all_transactions()
    
    def execute_query(self):
        """Ejecuta la consulta con los filtros aplicados"""
        filtros = {}
        
        if self.query_tipo_var.get():
            filtros['tipo'] = self.query_tipo_var.get()
        
        if self.query_cliente_var.get():
            # Buscar cliente por nombre
            cliente_nombre = self.query_cliente_var.get()
            for cliente in self.concesionaria.clientes.values():
                if cliente.nombre_completo == cliente_nombre:
                    filtros['id_cliente'] = cliente.id_persona
                    break
        
        if self.query_empleado_var.get():
            # Buscar empleado por nombre
            empleado_nombre = self.query_empleado_var.get()
            for empleado in self.concesionaria.empleados.values():
                if empleado.nombre_completo == empleado_nombre:
                    filtros['id_empleado'] = empleado.id_persona
                    break
        
        if self.query_fecha_desde_var.get():
            filtros['fecha_desde'] = self.query_fecha_desde_var.get()
        
        if self.query_fecha_hasta_var.get():
            filtros['fecha_hasta'] = self.query_fecha_hasta_var.get()
        
        # Filtrar transacciones
        transacciones = self.concesionaria.get_transacciones_filtradas(filtros)
        
        # Aplicar filtros adicionales de monto
        if self.query_monto_min_var.get():
            monto_min = float(self.query_monto_min_var.get())
            transacciones = [t for t in transacciones if t.monto >= monto_min]
        
        if self.query_monto_max_var.get():
            monto_max = float(self.query_monto_max_var.get())
            transacciones = [t for t in transacciones if t.monto <= monto_max]
        
        # Actualizar tabla
        self.update_query_results(transacciones)
    
    def update_query_results(self, transacciones):
        """Actualiza la tabla de resultados"""
        # Limpiar tabla
        for item in self.query_tree.get_children():
            self.query_tree.delete(item)
        
        # Insertar resultados
        for transaccion in transacciones:
            # Obtener información del cliente
            cliente = self.concesionaria.clientes.get(transaccion.id_cliente)
            cliente_info = cliente.nombre_completo if cliente else "N/A"
            
            # Obtener información del empleado
            empleado = self.concesionaria.empleados.get(transaccion.id_empleado) if transaccion.id_empleado else None
            empleado_info = empleado.nombre_completo if empleado else "N/A"
            
            # Obtener información del vehículo
            vehiculo = self.concesionaria.vehiculos.get(transaccion.id_vehiculo)
            vehiculo_info = vehiculo.descripcion_completa if vehiculo else "N/A"
            
            self.query_tree.insert("", "end", values=(
                transaccion.fecha_formateada,
                transaccion.tipo.title(),
                cliente_info,
                empleado_info,
                vehiculo_info,
                transaccion.monto_formateado,
                transaccion.comision_formateada
            ))
    
    def load_all_transactions(self):
        """Carga todas las transacciones en la tabla de consultas"""
        self.update_query_results(self.concesionaria.transacciones)
    
    def clear_query_filters(self):
        """Limpia los filtros de consulta"""
        self.query_tipo_var.set("")
        self.query_cliente_var.set("")
        self.query_empleado_var.set("")
        self.query_fecha_desde_var.set("")
        self.query_fecha_hasta_var.set("")
        self.query_monto_min_var.set("")
        self.query_monto_max_var.set("")
        self.load_all_transactions()
    
 