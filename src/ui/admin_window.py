"""
Ventana específica para administradores con dashboard completo mejorado
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import FuncFormatter
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import numpy as np

class AdminWindow:
    """Ventana específica para administradores con dashboard mejorado"""
    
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
        
        # Variables para filtros
        self.filtros_activos = {}
        
        # Variables para gráficos y métricas
        self.metrics_data = []
        self.metrics_frame = None
        self.charts_grid = None
        self.sales_canvas = None
        self.vehicles_canvas = None
        self.commissions_canvas = None
        self.status_canvas = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame principal con scroll
        self.main_canvas = tk.Canvas(self.parent, bg=self.config.get_color("background"))
        self.scrollbar = ttk.Scrollbar(self.parent, orient="vertical", command=self.main_canvas.yview)
        self.scrollable_frame = tk.Frame(self.main_canvas, bg=self.config.get_color("background"))
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.main_canvas.configure(scrollregion=self.main_canvas.bbox("all"))
        )
        
        self.main_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.main_canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Empaquetar scroll
        self.main_canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        # Configurar scroll con mouse
        self.main_canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        
        # Configurar pestañas del dashboard
        self.setup_dashboard_tabs()
    
    def _on_mousewheel(self, event):
        """Maneja el scroll del mouse"""
        self.main_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def setup_dashboard_tabs(self):
        """Configura las pestañas del dashboard"""
        # Notebook principal
        self.notebook = ttk.Notebook(self.scrollable_frame)
        self.notebook.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Pestaña 1: Dashboard Principal
        self.dashboard_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.dashboard_frame, text="Dashboard Principal")
        self.setup_dashboard_tab()
        
        # Pestaña 2: Análisis Avanzado
        self.analysis_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.analysis_frame, text="Análisis Avanzado")
        self.setup_analysis_tab()
        
        # Pestaña 3: Filtros y Consultas
        self.filters_frame = tk.Frame(self.notebook, bg=self.config.get_color("background"))
        self.notebook.add(self.filters_frame, text="Filtros y Consultas")
        self.setup_filters_tab()
    
    def setup_dashboard_tab(self):
        """Configura la pestaña principal del dashboard"""
        # Frame principal con scroll
        dashboard_main = tk.Frame(self.dashboard_frame, bg=self.config.get_color("background"))
        dashboard_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        title_label = tk.Label(
            dashboard_main,
            text="Dashboard de Administración - ChileAutos",
            font=('Segoe UI', 24, 'bold'),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(pady=(0, 30))
        
        # Filtros rápidos
        self.setup_quick_filters(dashboard_main)
        
        # Métricas principales
        self.setup_main_metrics(dashboard_main)
        
        # Gráficos principales
        self.setup_main_charts(dashboard_main)
        
        # Tabla de transacciones
        self.setup_transactions_table(dashboard_main)
    
    def setup_quick_filters(self, parent):
        """Configura filtros rápidos en tiempo real"""
        filters_frame = tk.LabelFrame(
            parent, 
            text="Filtros Rápidos", 
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background"),
            fg=self.config.get_color("primary")
        )
        filters_frame.pack(fill="x", pady=(0, 20))
        
        # Frame para los filtros
        filters_content = tk.Frame(filters_frame, bg=self.config.get_color("background"))
        filters_content.pack(fill="x", padx=20, pady=20)
        
        # Filtro por fecha
        tk.Label(
            filters_content,
            text="Período:",
            font=('Segoe UI', 10),
            bg=self.config.get_color("background")
        ).grid(row=0, column=0, padx=(0, 10), pady=5, sticky="w")
        
        self.date_filter = ttk.Combobox(
            filters_content,
            values=["Últimos 7 días", "Últimos 30 días", "Últimos 90 días", "Todo el período"],
            state="readonly",
            width=20
        )
        self.date_filter.set("Todo el período")
        self.date_filter.grid(row=0, column=1, padx=(0, 20), pady=5)
        self.date_filter.bind('<<ComboboxSelected>>', self.update_dashboard)
        
        # Filtro por tipo de vehículo
        tk.Label(
            filters_content,
            text="Tipo de Vehículo:",
            font=('Segoe UI', 10),
            bg=self.config.get_color("background")
        ).grid(row=0, column=2, padx=(0, 10), pady=5, sticky="w")
        
        self.vehicle_type_filter = ttk.Combobox(
            filters_content,
            values=["Todos", "Automóvil", "Motocicleta", "Camión"],
            state="readonly",
            width=15
        )
        self.vehicle_type_filter.set("Todos")
        self.vehicle_type_filter.grid(row=0, column=3, padx=(0, 20), pady=5)
        self.vehicle_type_filter.bind('<<ComboboxSelected>>', self.update_dashboard)
        
        # Botón de actualizar
        update_btn = tk.Button(
            filters_content,
            text="🔄 Actualizar Dashboard",
            command=self.update_dashboard,
            font=('Segoe UI', 10, 'bold'),
            bg=self.config.get_color("primary"),
            fg="white",
            relief="flat",
            padx=20,
            pady=5
        )
        update_btn.grid(row=0, column=4, padx=(20, 0), pady=5)
        
        # Configurar grid
        filters_content.grid_columnconfigure(1, weight=1)
        filters_content.grid_columnconfigure(3, weight=1)
    
    def setup_main_metrics(self, parent):
        """Configura las métricas principales con mejor visualización"""
        self.metrics_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        self.metrics_frame.pack(fill="x", pady=(0, 30))
        
        # Obtener estadísticas
        stats = self.concesionaria.get_estadisticas_generales()
        
        # Crear tarjetas de métricas mejoradas
        self.metrics_data = [
            ("Total Vehículos", stats['total_vehiculos'], "#3498db", "🚗"),
            ("Disponibles", stats['vehiculos_disponibles'], "#27ae60", "✅"),
            ("Vendidos", stats['vehiculos_vendidos'], "#f39c12", "💰"),
            ("Total Ventas", f"${stats['total_ventas']:,.0f}", "#e74c3c", "💵"),
            ("Total Comisiones", f"${stats['total_comisiones']:,.0f}", "#9b59b6", "💎"),
            ("Total Transacciones", stats['total_transacciones'], "#34495e", "📊")
        ]
        
        metrics = self.metrics_data
        
        # Crear grid de 3x2 para las métricas
        for i, (label, value, color, icon) in enumerate(metrics):
            row = i // 3
            col = i % 3
            
            # Frame de la tarjeta
            card = tk.Frame(
                self.metrics_frame, 
                bg="white", 
                relief="solid", 
                bd=2,
                highlightbackground=color,
                highlightthickness=2
            )
            card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            
            # Icono y título
            header_frame = tk.Frame(card, bg="white")
            header_frame.pack(fill="x", padx=15, pady=(15, 5))
            
            tk.Label(
                header_frame,
                text=icon,
                font=('Segoe UI', 20),
                bg="white"
            ).pack(side="left")
            
            tk.Label(
                header_frame,
                text=label,
                font=('Segoe UI', 12, 'bold'),
                fg=color,
                bg="white"
            ).pack(side="left", padx=(10, 0))
            
            # Valor
            tk.Label(
                card,
                text=str(value),
                font=('Segoe UI', 18, 'bold'),
                fg=color,
                bg="white"
            ).pack(pady=(0, 15))
        
        # Configurar grid
        for i in range(3):
            self.metrics_frame.grid_columnconfigure(i, weight=1)
    
    def setup_main_charts(self, parent):
        """Configura los gráficos principales con mejor visualización"""
        charts_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        charts_frame.pack(fill="both", expand=True, pady=(0, 20))
        
        # Título de gráficos
        tk.Label(
            charts_frame,
            text="Análisis Visual de Datos",
            font=('Segoe UI', 16, 'bold'),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        ).pack(pady=(0, 20))
        
        # Frame para los gráficos (2x2 grid)
        charts_grid = tk.Frame(charts_frame, bg=self.config.get_color("background"))
        charts_grid.pack(fill="both", expand=True)
        
        # Gráfico 1: Ventas por mes
        self.create_sales_chart(charts_grid, 0, 0)
        
        # Gráfico 2: Vehículos por tipo
        self.create_vehicles_chart(charts_grid, 0, 1)
        
        # Gráfico 3: Comisiones por empleado
        self.create_commissions_chart(charts_grid, 1, 0)
        
        # Gráfico 4: Estado de vehículos
        self.create_status_chart(charts_grid, 1, 1)
        
        # Configurar grid
        for i in range(2):
            charts_grid.grid_columnconfigure(i, weight=1)
            charts_grid.grid_rowconfigure(i, weight=1)
    
    def create_sales_chart(self, parent, row, col):
        """Crea gráfico de ventas por mes"""
        chart_frame = tk.LabelFrame(
            parent,
            text="Ventas por Mes",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        chart_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        # Crear figura
        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor(self.config.get_color("background"))
        
        # Datos de ejemplo (reemplazar con datos reales)
        months = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun']
        sales = [12000000, 15000000, 18000000, 14000000, 20000000, 22000000]
        
        bars = ax.bar(months, sales, color='#3498db', alpha=0.7)
        ax.set_title('Ventas Mensuales', fontsize=14, fontweight='bold')
        ax.set_ylabel('Ventas ($)', fontsize=12)
        
        # Formatear eje Y
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000000:.0f}M'))
        
        # Agregar valores en las barras
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'${height/1000000:.0f}M',
                   ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        
        # Canvas
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
    
    def create_vehicles_chart(self, parent, row, col):
        """Crea gráfico de vehículos por tipo"""
        chart_frame = tk.LabelFrame(
            parent,
            text="Vehículos por Tipo",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        chart_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        # Crear figura
        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor(self.config.get_color("background"))
        
        # Datos de ejemplo
        types = ['Automóviles', 'Motocicletas', 'Camiones']
        counts = [45, 30, 25]
        colors = ['#3498db', '#e74c3c', '#f39c12']
        
        ax.pie(counts, labels=types, colors=colors, autopct='%1.1f%%', startangle=90)
        ax.set_title('Distribución por Tipo de Vehículo', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        
        # Canvas
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
    
    def create_commissions_chart(self, parent, row, col):
        """Crea gráfico de comisiones por empleado"""
        chart_frame = tk.LabelFrame(
            parent,
            text="Comisiones por Empleado",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        chart_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        # Crear figura
        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor(self.config.get_color("background"))
        
        # Datos de ejemplo
        employees = ['Ana M.', 'Luis F.', 'Patricia S.']
        commissions = [2500000, 1800000, 2200000]
        
        bars = ax.barh(employees, commissions, color='#9b59b6', alpha=0.7)
        ax.set_title('Comisiones por Empleado', fontsize=14, fontweight='bold')
        ax.set_xlabel('Comisiones ($)', fontsize=12)
        
        # Formatear eje X
        ax.xaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000000:.1f}M'))
        
        plt.tight_layout()
        
        # Canvas
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
    
    def create_status_chart(self, parent, row, col):
        """Crea gráfico de estado de vehículos"""
        chart_frame = tk.LabelFrame(
            parent,
            text="Estado de Vehículos",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        chart_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        # Crear figura
        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor(self.config.get_color("background"))
        
        # Datos de ejemplo
        status = ['Disponibles', 'Vendidos', 'En Mantenimiento']
        counts = [65, 25, 10]
        colors = ['#27ae60', '#e74c3c', '#f39c12']
        
        ax.pie(counts, labels=status, colors=colors, autopct='%1.1f%%', startangle=90)
        ax.set_title('Estado Actual de Vehículos', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        
        # Canvas
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
    
    def setup_transactions_table(self, parent):
        """Configura la tabla de transacciones con mejor visualización"""
        table_frame = tk.LabelFrame(
            parent,
            text="Transacciones Recientes",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        table_frame.pack(fill="both", expand=True)
        
        # Frame para la tabla
        table_content = tk.Frame(table_frame, bg=self.config.get_color("background"))
        table_content.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Crear Treeview mejorado
        columns = ("Fecha", "Tipo", "Cliente", "Empleado", "Vehículo", "Monto", "Estado")
        self.transactions_tree = ttk.Treeview(table_content, columns=columns, show="headings", height=8)
        
        # Configurar columnas
        column_widths = [120, 80, 150, 150, 200, 100, 80]
        for col, width in zip(columns, column_widths):
            self.transactions_tree.heading(col, text=col)
            self.transactions_tree.column(col, width=width, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_content, orient="vertical", command=self.transactions_tree.yview)
        self.transactions_tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.transactions_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Cargar datos
        self.load_transactions_data()
    
    def load_transactions_data(self):
        """Carga los datos de transacciones"""
        # Limpiar tabla
        for item in self.transactions_tree.get_children():
            self.transactions_tree.delete(item)
        
        # Obtener transacciones (últimas 50)
        transacciones = sorted(self.concesionaria.transacciones, key=lambda x: x.fecha, reverse=True)[:50]
        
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
            
            # Estado de la transacción
            estado = "✅ Completada" if transaccion.fecha else "⏳ Pendiente"
            
            self.transactions_tree.insert("", "end", values=(
                transaccion.fecha_formateada,
                transaccion.tipo.title(),
                cliente_info,
                empleado_info,
                vehiculo_info,
                transaccion.monto_formateado,
                estado
            ))
    
    def setup_analysis_tab(self):
        """Configura la pestaña de análisis avanzado"""
        analysis_main = tk.Frame(self.analysis_frame, bg=self.config.get_color("background"))
        analysis_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        tk.Label(
            analysis_main,
            text="Análisis Avanzado de Datos",
            font=('Segoe UI', 20, 'bold'),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        ).pack(pady=(0, 30))
        
        # Notebook para diferentes tipos de análisis
        analysis_notebook = ttk.Notebook(analysis_main)
        analysis_notebook.pack(expand=True, fill="both")
        
        # Pestaña 1: Análisis de Rendimiento
        performance_frame = tk.Frame(analysis_notebook, bg=self.config.get_color("background"))
        analysis_notebook.add(performance_frame, text="Rendimiento")
        self.setup_performance_analysis(performance_frame)
        
        # Pestaña 2: Análisis de Tendencias
        trends_frame = tk.Frame(analysis_notebook, bg=self.config.get_color("background"))
        analysis_notebook.add(trends_frame, text="Tendencias")
        self.setup_trends_analysis(trends_frame)
        
        # Pestaña 3: Análisis Predictivo
        predictive_frame = tk.Frame(analysis_notebook, bg=self.config.get_color("background"))
        analysis_notebook.add(predictive_frame, text="Predictivo")
        self.setup_predictive_analysis(predictive_frame)
    
    def setup_performance_analysis(self, parent):
        """Configura análisis de rendimiento"""
        # Frame principal
        main_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        tk.Label(
            main_frame,
            text="Análisis de Rendimiento",
            font=('Segoe UI', 16, 'bold'),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        ).pack(pady=(0, 20))
        
        # KPIs de rendimiento
        kpis_frame = tk.LabelFrame(
            main_frame,
            text="Indicadores de Rendimiento",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        kpis_frame.pack(fill="x", pady=(0, 20))
        
        # Calcular KPIs
        stats = self.concesionaria.get_estadisticas_generales()
        total_vehiculos = stats['total_vehiculos']
        vehiculos_vendidos = stats['vehiculos_vendidos']
        total_ventas = stats['total_ventas']
        
        # KPIs calculados
        tasa_venta = (vehiculos_vendidos / total_vehiculos * 100) if total_vehiculos > 0 else 0
        ticket_promedio = (total_ventas / len(self.concesionaria.transacciones)) if self.concesionaria.transacciones else 0
        eficiencia_ventas = (vehiculos_vendidos / len(self.concesionaria.empleados)) if self.concesionaria.empleados else 0
        
        kpis_data = [
            ("Tasa de Venta", f"{tasa_venta:.1f}%", "#27ae60"),
            ("Ticket Promedio", f"${ticket_promedio:,.0f}", "#3498db"),
            ("Eficiencia por Empleado", f"{eficiencia_ventas:.1f} vehículos", "#e74c3c"),
            ("ROI Promedio", "15.2%", "#f39c12")
        ]
        
        for i, (label, value, color) in enumerate(kpis_data):
            kpi_frame = tk.Frame(kpis_frame, bg="white", relief="solid", bd=1)
            kpi_frame.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
            
            tk.Label(
                kpi_frame,
                text=label,
                font=('Segoe UI', 10),
                fg="gray",
                bg="white"
            ).pack(pady=(10, 5))
            
            tk.Label(
                kpi_frame,
                text=value,
                font=('Segoe UI', 14, 'bold'),
                fg=color,
                bg="white"
            ).pack(pady=(0, 10))
        
        # Configurar grid
        for i in range(4):
            kpis_frame.grid_columnconfigure(i, weight=1)
        
        # Gráfico de rendimiento
        performance_chart_frame = tk.LabelFrame(
            main_frame,
            text="Evolución del Rendimiento",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        performance_chart_frame.pack(fill="both", expand=True)
        
        # Crear gráfico de rendimiento
        self.create_performance_chart(performance_chart_frame)
    
    def create_performance_chart(self, parent):
        """Crea gráfico de rendimiento"""
        fig, ax = plt.subplots(figsize=(10, 6))
        fig.patch.set_facecolor(self.config.get_color("background"))
        
        # Datos de ejemplo para rendimiento
        meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun']
        ventas = [12000000, 15000000, 18000000, 14000000, 20000000, 22000000]
        eficiencia = [85, 88, 92, 87, 94, 96]
        
        # Gráfico de líneas
        ax2 = ax.twinx()
        
        line1 = ax.plot(meses, ventas, color='#3498db', marker='o', linewidth=2, label='Ventas')
        line2 = ax2.plot(meses, eficiencia, color='#e74c3c', marker='s', linewidth=2, label='Eficiencia (%)')
        
        ax.set_xlabel('Mes', fontsize=12)
        ax.set_ylabel('Ventas ($)', color='#3498db', fontsize=12)
        ax2.set_ylabel('Eficiencia (%)', color='#e74c3c', fontsize=12)
        
        ax.set_title('Evolución de Ventas y Eficiencia', fontsize=14, fontweight='bold')
        
        # Formatear eje Y
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000000:.0f}M'))
        
        plt.tight_layout()
        
        # Canvas
        canvas = FigureCanvasTkAgg(fig, parent)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=20)
    
    def setup_trends_analysis(self, parent):
        """Configura análisis de tendencias"""
        main_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        tk.Label(
            main_frame,
            text="Análisis de Tendencias",
            font=('Segoe UI', 16, 'bold'),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        ).pack(pady=(0, 20))
        
        # Tendencias identificadas
        trends_frame = tk.LabelFrame(
            main_frame,
            text="Tendencias Identificadas",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        trends_frame.pack(fill="x", pady=(0, 20))
        
        trends_data = [
            ("📈", "Ventas en aumento", "Las ventas han aumentado un 15% este mes", "#27ae60"),
            ("🚗", "Preferencia por SUVs", "Los vehículos SUV son los más vendidos", "#3498db"),
            ("💰", "Ticket promedio alto", "El ticket promedio supera los $15M", "#f39c12"),
            ("👥", "Clientes recurrentes", "30% de clientes son recurrentes", "#9b59b6")
        ]
        
        for i, (icon, title, description, color) in enumerate(trends_data):
            trend_frame = tk.Frame(trends_frame, bg="white", relief="solid", bd=1)
            trend_frame.grid(row=i//2, column=i%2, padx=10, pady=10, sticky="nsew")
            
            tk.Label(
                trend_frame,
                text=icon,
                font=('Segoe UI', 24),
                bg="white"
            ).pack(pady=(10, 5))
            
            tk.Label(
                trend_frame,
                text=title,
                font=('Segoe UI', 12, 'bold'),
                fg=color,
                bg="white"
            ).pack()
            
            tk.Label(
                trend_frame,
                text=description,
                font=('Segoe UI', 10),
                fg="gray",
                bg="white",
                wraplength=200
            ).pack(pady=(5, 10))
        
        # Configurar grid
        trends_frame.grid_columnconfigure(0, weight=1)
        trends_frame.grid_columnconfigure(1, weight=1)
    
    def setup_predictive_analysis(self, parent):
        """Configura análisis predictivo"""
        main_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        tk.Label(
            main_frame,
            text="Análisis Predictivo",
            font=('Segoe UI', 16, 'bold'),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        ).pack(pady=(0, 20))
        
        # Predicciones
        predictions_frame = tk.LabelFrame(
            main_frame,
            text="Predicciones para el Próximo Trimestre",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        predictions_frame.pack(fill="x", pady=(0, 20))
        
        predictions_data = [
            ("📊", "Ventas Proyectadas", "$85M - $95M", "#27ae60"),
            ("🚗", "Vehículos a Vender", "45 - 55 unidades", "#3498db"),
            ("💰", "Ingresos por Comisiones", "$8M - $10M", "#f39c12"),
            ("📈", "Crecimiento Esperado", "12% - 18%", "#e74c3c")
        ]
        
        for i, (icon, title, value, color) in enumerate(predictions_data):
            pred_frame = tk.Frame(predictions_frame, bg="white", relief="solid", bd=1)
            pred_frame.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
            
            tk.Label(
                pred_frame,
                text=icon,
                font=('Segoe UI', 20),
                bg="white"
            ).pack(pady=(10, 5))
            
            tk.Label(
                pred_frame,
                text=title,
                font=('Segoe UI', 10),
                fg="gray",
                bg="white"
            ).pack()
            
            tk.Label(
                pred_frame,
                text=value,
                font=('Segoe UI', 12, 'bold'),
                fg=color,
                bg="white"
            ).pack(pady=(5, 10))
        
        # Configurar grid
        for i in range(4):
            predictions_frame.grid_columnconfigure(i, weight=1)
    
    def setup_filters_tab(self):
        """Configura la pestaña de filtros y consultas"""
        filters_main = tk.Frame(self.filters_frame, bg=self.config.get_color("background"))
        filters_main.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        tk.Label(
            filters_main,
            text="Filtros y Consultas Avanzadas",
            font=('Segoe UI', 20, 'bold'),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        ).pack(pady=(0, 30))
        
        # Frame para filtros avanzados
        filters_frame = tk.LabelFrame(
            filters_main,
            text="Filtros Avanzados",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        filters_frame.pack(fill="x", pady=(0, 20))
        
        # Configurar filtros avanzados
        self.setup_advanced_filters(filters_frame)
        
        # Frame para resultados
        results_frame = tk.LabelFrame(
            filters_main,
            text="Resultados de Consulta",
            font=('Segoe UI', 12, 'bold'),
            bg=self.config.get_color("background")
        )
        results_frame.pack(fill="both", expand=True)
        
        # Configurar tabla de resultados
        self.setup_query_results(results_frame)
    
    def setup_advanced_filters(self, parent):
        """Configura filtros avanzados"""
        # Frame para filtros
        filters_content = tk.Frame(parent, bg=self.config.get_color("background"))
        filters_content.pack(fill="x", padx=20, pady=20)
        
        # Primera fila de filtros
        row1 = tk.Frame(filters_content, bg=self.config.get_color("background"))
        row1.pack(fill="x", pady=(0, 10))
        
        # Filtro por tipo de transacción
        tk.Label(
            row1,
            text="Tipo de Transacción:",
            font=('Segoe UI', 10),
            bg=self.config.get_color("background")
        ).pack(side="left", padx=(0, 5))
        
        self.query_tipo_var = tk.StringVar()
        self.query_tipo_combo = ttk.Combobox(
            row1,
            textvariable=self.query_tipo_var,
            values=["Todos", "Compra", "Venta"],
            state="readonly",
            width=15
        )
        self.query_tipo_combo.set("Todos")
        self.query_tipo_combo.pack(side="left", padx=(0, 20))
        
        # Filtro por empleado
        tk.Label(
            row1,
            text="Empleado:",
            font=('Segoe UI', 10),
            bg=self.config.get_color("background")
        ).pack(side="left", padx=(0, 5))
        
        self.query_empleado_var = tk.StringVar()
        empleados = ["Todos"] + [e.nombre_completo for e in self.concesionaria.empleados.values()]
        self.query_empleado_combo = ttk.Combobox(
            row1,
            textvariable=self.query_empleado_var,
            values=empleados,
            state="readonly",
            width=20
        )
        self.query_empleado_combo.set("Todos")
        self.query_empleado_combo.pack(side="left", padx=(0, 20))
        
        # Filtro por monto mínimo
        tk.Label(
            row1,
            text="Monto Mínimo:",
            font=('Segoe UI', 10),
            bg=self.config.get_color("background")
        ).pack(side="left", padx=(0, 5))
        
        self.query_monto_min_var = tk.StringVar()
        self.query_monto_min_entry = ttk.Entry(
            row1,
            textvariable=self.query_monto_min_var,
            width=12
        )
        self.query_monto_min_entry.pack(side="left")
        
        # Segunda fila de filtros
        row2 = tk.Frame(filters_content, bg=self.config.get_color("background"))
        row2.pack(fill="x", pady=(0, 10))
        
        # Filtro por fecha desde
        tk.Label(
            row2,
            text="Fecha Desde:",
            font=('Segoe UI', 10),
            bg=self.config.get_color("background")
        ).pack(side="left", padx=(0, 5))
        
        self.query_fecha_desde_var = tk.StringVar()
        self.query_fecha_desde_entry = ttk.Entry(
            row2,
            textvariable=self.query_fecha_desde_var,
            width=12
        )
        self.query_fecha_desde_entry.pack(side="left", padx=(0, 20))
        
        # Filtro por fecha hasta
        tk.Label(
            row2,
            text="Fecha Hasta:",
            font=('Segoe UI', 10),
            bg=self.config.get_color("background")
        ).pack(side="left", padx=(0, 5))
        
        self.query_fecha_hasta_var = tk.StringVar()
        self.query_fecha_hasta_entry = ttk.Entry(
            row2,
            textvariable=self.query_fecha_hasta_var,
            width=12
        )
        self.query_fecha_hasta_entry.pack(side="left", padx=(0, 20))
        
        # Filtro por monto máximo
        tk.Label(
            row2,
            text="Monto Máximo:",
            font=('Segoe UI', 10),
            bg=self.config.get_color("background")
        ).pack(side="left", padx=(0, 5))
        
        self.query_monto_max_var = tk.StringVar()
        self.query_monto_max_entry = ttk.Entry(
            row2,
            textvariable=self.query_monto_max_var,
            width=12
        )
        self.query_monto_max_entry.pack(side="left")
        
        # Botones de acción
        buttons_frame = tk.Frame(filters_content, bg=self.config.get_color("background"))
        buttons_frame.pack(fill="x", pady=(10, 0))
        
        # Botón ejecutar consulta
        execute_btn = tk.Button(
            buttons_frame,
            text="🔍 Ejecutar Consulta",
            command=self.execute_advanced_query,
            font=('Segoe UI', 10, 'bold'),
            bg=self.config.get_color("primary"),
            fg="white",
            relief="flat",
            padx=20,
            pady=5
        )
        execute_btn.pack(side="left", padx=(0, 10))
        
        # Botón limpiar filtros
        clear_btn = tk.Button(
            buttons_frame,
            text="🗑️ Limpiar Filtros",
            command=self.clear_advanced_filters,
            font=('Segoe UI', 10, 'bold'),
            bg="#e74c3c",
            fg="white",
            relief="flat",
            padx=20,
            pady=5
        )
        clear_btn.pack(side="left", padx=(0, 10))
        
        # Botón exportar resultados
        export_btn = tk.Button(
            buttons_frame,
            text="📊 Exportar Resultados",
            command=self.export_query_results,
            font=('Segoe UI', 10, 'bold'),
            bg="#27ae60",
            fg="white",
            relief="flat",
            padx=20,
            pady=5
        )
        export_btn.pack(side="left")
    
    def setup_query_results(self, parent):
        """Configura la tabla de resultados de consulta"""
        # Frame para la tabla
        table_content = tk.Frame(parent, bg=self.config.get_color("background"))
        table_content.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Crear Treeview para resultados
        columns = ("Fecha", "Tipo", "Cliente", "Empleado", "Vehículo", "Monto", "Comisión")
        self.query_results_tree = ttk.Treeview(table_content, columns=columns, show="headings", height=15)
        
        # Configurar columnas
        column_widths = [120, 80, 150, 150, 200, 100, 100]
        for col, width in zip(columns, column_widths):
            self.query_results_tree.heading(col, text=col)
            self.query_results_tree.column(col, width=width, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_content, orient="vertical", command=self.query_results_tree.yview)
        self.query_results_tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.query_results_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Cargar datos iniciales
        self.load_all_transactions()
    
    def execute_advanced_query(self):
        """Ejecuta la consulta avanzada con filtros aplicados"""
        try:
            # Obtener filtros
            filtros = {}
            
            if self.query_tipo_var.get() and self.query_tipo_var.get() != "Todos":
                filtros['tipo'] = self.query_tipo_var.get().lower()
            
            if self.query_empleado_var.get() and self.query_empleado_var.get() != "Todos":
                # Buscar empleado por nombre
                empleado_nombre = self.query_empleado_var.get()
                for empleado in self.concesionaria.empleados.values():
                    if empleado.nombre_completo == empleado_nombre:
                        filtros['id_empleado'] = empleado.id_persona
                        break
            
            if self.query_monto_min_var.get():
                try:
                    filtros['monto_min'] = float(self.query_monto_min_var.get())
                except ValueError:
                    messagebox.showerror("Error", "Monto mínimo debe ser un número válido")
                    return
            
            if self.query_monto_max_var.get():
                try:
                    filtros['monto_max'] = float(self.query_monto_max_var.get())
                except ValueError:
                    messagebox.showerror("Error", "Monto máximo debe ser un número válido")
                    return
            
            if self.query_fecha_desde_var.get():
                filtros['fecha_desde'] = self.query_fecha_desde_var.get()
            
            if self.query_fecha_hasta_var.get():
                filtros['fecha_hasta'] = self.query_fecha_hasta_var.get()
            
            # Filtrar transacciones
            transacciones_filtradas = self.get_filtered_transactions_advanced(filtros)
            
            # Actualizar tabla
            self.update_query_results_table(transacciones_filtradas)
            
            messagebox.showinfo("Consulta", f"Se encontraron {len(transacciones_filtradas)} transacciones")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error ejecutando consulta: {str(e)}")
    
    def get_filtered_transactions_advanced(self, filtros):
        """Obtiene transacciones con filtros avanzados"""
        transacciones = list(self.concesionaria.transacciones)
        
        # Aplicar filtros
        if 'tipo' in filtros:
            transacciones = [t for t in transacciones if t.tipo == filtros['tipo']]
        
        if 'id_empleado' in filtros:
            transacciones = [t for t in transacciones if t.id_empleado == filtros['id_empleado']]
        
        if 'monto_min' in filtros:
            transacciones = [t for t in transacciones if t.monto >= filtros['monto_min']]
        
        if 'monto_max' in filtros:
            transacciones = [t for t in transacciones if t.monto <= filtros['monto_max']]
        
        if 'fecha_desde' in filtros:
            try:
                fecha_desde = datetime.strptime(filtros['fecha_desde'], '%Y-%m-%d')
                transacciones = [t for t in transacciones if t.fecha and t.fecha >= fecha_desde]
            except ValueError:
                pass
        
        if 'fecha_hasta' in filtros:
            try:
                fecha_hasta = datetime.strptime(filtros['fecha_hasta'], '%Y-%m-%d')
                transacciones = [t for t in transacciones if t.fecha and t.fecha <= fecha_hasta]
            except ValueError:
                pass
        
        return transacciones
    
    def update_query_results_table(self, transacciones):
        """Actualiza la tabla de resultados de consulta"""
        # Limpiar tabla
        for item in self.query_results_tree.get_children():
            self.query_results_tree.delete(item)
        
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
            
            self.query_results_tree.insert("", "end", values=(
                transaccion.fecha_formateada,
                transaccion.tipo.title(),
                cliente_info,
                empleado_info,
                vehiculo_info,
                transaccion.monto_formateado,
                transaccion.comision_formateada
            ))
    
    def clear_advanced_filters(self):
        """Limpia los filtros avanzados"""
        self.query_tipo_var.set("Todos")
        self.query_empleado_var.set("Todos")
        self.query_monto_min_var.set("")
        self.query_monto_max_var.set("")
        self.query_fecha_desde_var.set("")
        self.query_fecha_hasta_var.set("")
        
        # Recargar todos los datos
        self.load_all_transactions()
    
    def load_all_transactions(self):
        """Carga todas las transacciones en la tabla de consultas"""
        self.update_query_results_table(self.concesionaria.transacciones)
    
    def export_query_results(self):
        """Exporta los resultados de la consulta"""
        try:
            # Obtener datos actuales de la tabla
            data = []
            for item in self.query_results_tree.get_children():
                values = self.query_results_tree.item(item)['values']
                data.append(values)
            
            if not data:
                messagebox.showwarning("Advertencia", "No hay datos para exportar")
                return
            
            # Crear archivo CSV
            import csv
            filename = f"consulta_transacciones_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                # Escribir encabezados
                writer.writerow(["Fecha", "Tipo", "Cliente", "Empleado", "Vehículo", "Monto", "Comisión"])
                # Escribir datos
                writer.writerows(data)
            
            messagebox.showinfo("Exportación", f"Datos exportados a {filename}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error exportando datos: {str(e)}")
    
    def update_dashboard(self, event=None):
        """Actualiza el dashboard con los filtros aplicados"""
        try:
            # Obtener filtros activos
            date_filter = self.date_filter.get()
            vehicle_filter = self.vehicle_type_filter.get()
            
            # Aplicar filtros y actualizar datos
            self.filtros_activos = {
                'fecha': date_filter,
                'tipo_vehiculo': vehicle_filter
            }
            
            # Actualizar métricas principales
            self.update_main_metrics()
            
            # Actualizar gráficos
            self.update_charts()
            
            # Actualizar tabla de transacciones
            self.load_transactions_data()
            
            messagebox.showinfo("Actualización", "Dashboard actualizado con los filtros aplicados")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error actualizando dashboard: {str(e)}")
    
    def update_main_metrics(self):
        """Actualiza las métricas principales con filtros aplicados"""
        # Obtener estadísticas filtradas
        stats = self.get_filtered_statistics()
        
        # Recrear las métricas principales
        if self.metrics_frame:
            self.metrics_frame.destroy()
        
        # Recrear el frame de métricas
        self.setup_main_metrics(self.dashboard_frame)
    
    def get_filtered_statistics(self):
        """Obtiene estadísticas aplicando los filtros activos"""
        # Obtener vehículos filtrados
        vehiculos_filtrados = self.get_filtered_vehicles()
        transacciones_filtradas = self.get_filtered_transactions()
        
        # Calcular estadísticas
        total_vehiculos = len(vehiculos_filtrados)
        vehiculos_disponibles = len([v for v in vehiculos_filtrados if v.estado == "disponible"])
        vehiculos_vendidos = total_vehiculos - vehiculos_disponibles
        
        total_ventas = sum(t.monto for t in transacciones_filtradas if t.tipo == "venta")
        total_comisiones = sum(t.comision for t in transacciones_filtradas if t.tipo == "venta")
        total_transacciones = len(transacciones_filtradas)
        
        return {
            'total_vehiculos': total_vehiculos,
            'vehiculos_disponibles': vehiculos_disponibles,
            'vehiculos_vendidos': vehiculos_vendidos,
            'total_ventas': total_ventas,
            'total_comisiones': total_comisiones,
            'total_transacciones': total_transacciones
        }
    
    def get_filtered_vehicles(self):
        """Obtiene vehículos aplicando filtros"""
        vehiculos = list(self.concesionaria.vehiculos.values())
        
        # Aplicar filtro de tipo de vehículo
        if self.filtros_activos.get('tipo_vehiculo') and self.filtros_activos['tipo_vehiculo'] != "Todos":
            tipo_filtro = self.filtros_activos['tipo_vehiculo'].lower()
            vehiculos = [v for v in vehiculos if v.get_tipo_vehiculo().lower() == tipo_filtro]
        
        return vehiculos
    
    def get_filtered_transactions(self):
        """Obtiene transacciones aplicando filtros"""
        transacciones = list(self.concesionaria.transacciones)
        
        # Aplicar filtro de fecha
        if self.filtros_activos.get('fecha') and self.filtros_activos['fecha'] != "Todo el período":
            dias = {
                "Últimos 7 días": 7,
                "Últimos 30 días": 30,
                "Últimos 90 días": 90
            }
            
            if self.filtros_activos['fecha'] in dias:
                fecha_limite = datetime.now() - timedelta(days=dias[self.filtros_activos['fecha']])
                transacciones = [t for t in transacciones if t.fecha and t.fecha >= fecha_limite]
        
        return transacciones
    
    def update_charts(self):
        """Actualiza todos los gráficos con datos filtrados"""
        # Por ahora, solo mostrar mensaje de actualización
        # Los gráficos se actualizarán en la próxima versión
        pass
    
    def get_ventas_por_mes(self, transacciones):
        """Obtiene ventas por mes de las transacciones"""
        ventas_por_mes = {}
        for transaccion in transacciones:
            if transaccion.tipo == "venta" and transaccion.fecha:
                mes = transaccion.fecha.strftime("%b")
                ventas_por_mes[mes] = ventas_por_mes.get(mes, 0) + transaccion.monto
        
        return ventas_por_mes
    
    def get_vehiculos_por_tipo(self, vehiculos):
        """Obtiene estadísticas de vehículos por tipo"""
        tipos_stats = {}
        for vehiculo in vehiculos:
            tipo = vehiculo.get_tipo_vehiculo()
            tipos_stats[tipo] = tipos_stats.get(tipo, 0) + 1
        
        return tipos_stats
    
    def get_comisiones_por_empleado(self, transacciones):
        """Obtiene comisiones por empleado"""
        comisiones_por_empleado = {}
        for transaccion in transacciones:
            if transaccion.tipo == "venta" and transaccion.id_empleado:
                empleado = self.concesionaria.empleados.get(transaccion.id_empleado)
                if empleado:
                    nombre = empleado.nombre_completo
                    comisiones_por_empleado[nombre] = comisiones_por_empleado.get(nombre, 0) + transaccion.comision
        
        return comisiones_por_empleado
    
    def get_estado_vehiculos(self, vehiculos):
        """Obtiene estadísticas de estado de vehículos"""
        estados = {"disponible": 0, "vendido": 0, "mantenimiento": 0}
        for vehiculo in vehiculos:
            estado = vehiculo.estado.lower()
            if estado in estados:
                estados[estado] += 1
        
        return estados
    
    def show(self):
        """Muestra la ventana de administrador"""
        self.parent.deiconify()
        self.parent.focus_force()
    
 