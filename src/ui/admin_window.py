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
        metrics_frame = tk.Frame(parent, bg=self.config.get_color("background"))
        metrics_frame.pack(fill="x", pady=(0, 30))
        
        # Obtener estadísticas
        stats = self.concesionaria.get_estadisticas_generales()
        
        # Crear tarjetas de métricas mejoradas
        metrics = [
            ("Total Vehículos", stats['total_vehiculos'], "#3498db", "🚗"),
            ("Disponibles", stats['vehiculos_disponibles'], "#27ae60", "✅"),
            ("Vendidos", stats['vehiculos_vendidos'], "#f39c12", "💰"),
            ("Total Ventas", f"${stats['total_ventas']:,.0f}", "#e74c3c", "💵"),
            ("Total Comisiones", f"${stats['total_comisiones']:,.0f}", "#9b59b6", "💎"),
            ("Total Transacciones", stats['total_transacciones'], "#34495e", "📊")
        ]
        
        # Crear grid de 3x2 para las métricas
        for i, (label, value, color, icon) in enumerate(metrics):
            row = i // 3
            col = i % 3
            
            # Frame de la tarjeta
            card = tk.Frame(
                metrics_frame, 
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
            metrics_frame.grid_columnconfigure(i, weight=1)
    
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
        
        # Aquí irían más análisis avanzados
        tk.Label(
            analysis_main,
            text="Análisis avanzado en desarrollo...",
            font=('Segoe UI', 14),
            fg=self.config.get_color("text_light"),
            bg=self.config.get_color("background")
        ).pack()
    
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
        
        # Aquí irían filtros avanzados
        tk.Label(
            filters_main,
            text="Filtros avanzados en desarrollo...",
            font=('Segoe UI', 14),
            fg=self.config.get_color("text_light"),
            bg=self.config.get_color("background")
        ).pack()
    
    def update_dashboard(self, event=None):
        """Actualiza el dashboard con los filtros aplicados"""
        try:
            # Obtener filtros activos
            date_filter = self.date_filter.get()
            vehicle_filter = self.vehicle_type_filter.get()
            
            # Aplicar filtros y actualizar datos
            # (Aquí se implementaría la lógica de filtrado)
            
            # Actualizar gráficos y tablas
            self.load_transactions_data()
            
            messagebox.showinfo("Actualización", "Dashboard actualizado con los filtros aplicados")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error actualizando dashboard: {str(e)}")
    
    def show(self):
        """Muestra la ventana de administrador"""
        self.parent.deiconify()
        self.parent.focus_force()
    
 