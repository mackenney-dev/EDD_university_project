"""
Módulo para el dashboard de administrador - Versión modular
"""
import tkinter as tk
from tkinter import ttk, messagebox
from src.config import COLORS, FONTS, SPACING


class DashboardUI:
    """Módulo para manejar el dashboard de administrador"""
    
    def __init__(self, app):
        self.app = app

    def show_admin_dashboard(self):
        """Mostrar dashboard completo para administradores"""
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True)
        # Botón volver al dashboard
        def volver_dashboard():
            self.app.show_menu("administrador")
        ttk.Button(main_container, text="⬅️ Volver al Dashboard", style="Modern.TButton", command=volver_dashboard).pack(anchor="w", padx=SPACING['xl'], pady=(SPACING['md'], 0))
        
        # Header del dashboard
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(SPACING['xl'], SPACING['lg']))
        
        # Información del administrador
        if self.app.current_user:
            nombre = self.app.current_user.get('nombre', '')
            apellido = self.app.current_user.get('apellido', '')
            ttk.Label(header_frame, text=f"👑 {nombre} {apellido} - Administrador", 
                     font=(FONTS['family'], 20, "bold"), 
                     foreground=COLORS['warning'], 
                     background=COLORS['bg']).pack()
        
        # Crear notebook para pestañas del dashboard
        notebook = ttk.Notebook(main_container)
        notebook.pack(fill="both", expand=True, padx=SPACING['lg'], pady=SPACING['md'])
        
        # Pestaña 1: Resumen General
        summary_frame = ttk.Frame(notebook, style="TFrame")
        notebook.add(summary_frame, text="📊 Resumen General")
        self.create_summary_tab(summary_frame)
        
        # Pestaña 2: KPIs y Estadísticas
        kpis_frame = ttk.Frame(notebook, style="TFrame")
        notebook.add(kpis_frame, text="💰 KPIs y Estadísticas")
        self.create_kpis_tab(kpis_frame)
        
        # Pestaña 3: Gráficos
        charts_frame = ttk.Frame(notebook, style="TFrame")
        notebook.add(charts_frame, text="📈 Gráficos")
        self.create_charts_tab(charts_frame)
        
        # Pestaña 4: Query by Example
        qbe_frame = ttk.Frame(notebook, style="TFrame")
        notebook.add(qbe_frame, text="🔍 Query by Example")
        self.create_qbe_tab(qbe_frame)

    def create_summary_tab(self, parent):
        """Crear pestaña de resumen general"""
        container = ttk.Frame(parent, style="TFrame")
        container.pack(fill="both", expand=True, padx=SPACING['lg'], pady=SPACING['lg'])
        
        ttk.Label(container, text="📊 Resumen General del Sistema", 
                 font=(FONTS['family'], 18, "bold"),
                 foreground=COLORS['primary'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['lg']))
        
        metrics_grid = ttk.Frame(container, style="TFrame")
        metrics_grid.pack(fill="x", pady=SPACING['md'])
        
        try:
            total_vehicles = 0
            total_value = 0.0
            vehicles_by_type = {}
            
            for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
                df = self.app.csv_manager.load_vehicles_from_csv(vehicle_type)
                if not df.empty:
                    count = len(df)
                    value = df['Precio'].sum()
                    total_vehicles += count
                    total_value += value
                    vehicles_by_type[vehicle_type] = count
            
            metrics = [
                ("🚗 Total Vehículos", f"{total_vehicles}", COLORS['primary']),
                ("💰 Valor Total", f"${total_value:,.2f}", COLORS['success']),
                ("📈 Promedio Precio", f"${total_value/total_vehicles:,.2f}" if total_vehicles > 0 else "$0", COLORS['accent']),
                ("🎯 Vehículos Disponibles", f"{total_vehicles}", COLORS['warning'])
            ]
            
            for i, (title, value, color) in enumerate(metrics):
                metric_frame = ttk.Frame(metrics_grid, style="Card.TFrame", padding=SPACING['lg'])
                metric_frame.grid(row=0, column=i, padx=SPACING['sm'], pady=SPACING['sm'], sticky="nsew")
                
                ttk.Label(metric_frame, text=title, 
                         font=FONTS['card_text'],
                         foreground=COLORS['text_light'],
                         background=COLORS['card_bg']).pack(anchor="w")
                
                ttk.Label(metric_frame, text=value, 
                         font=(FONTS['family'], 20, "bold"),
                         foreground=color,
                         background=COLORS['card_bg']).pack(anchor="w", pady=(SPACING['xs'], 0))
            
            for i in range(4):
                metrics_grid.columnconfigure(i, weight=1)
            
            # Desglose por tipo
            breakdown_frame = ttk.LabelFrame(container, text="📋 Desglose por Tipo de Vehículo", padding=SPACING['lg'])
            breakdown_frame.pack(fill="x", pady=SPACING['lg'])
            
            breakdown_grid = ttk.Frame(breakdown_frame, style="TFrame")
            breakdown_grid.pack(fill="x")
            
            vehicle_icons = {'automoviles': '🚗', 'motocicletas': '🏍️', 'camiones': '🚛'}
            
            for i, (vehicle_type, count) in enumerate(vehicles_by_type.items()):
                type_frame = ttk.Frame(breakdown_grid, style="Card.TFrame", padding=SPACING['md'])
                type_frame.grid(row=0, column=i, padx=SPACING['sm'], pady=SPACING['sm'], sticky="nsew")
                
                icon = vehicle_icons.get(vehicle_type, '🚗')
                ttk.Label(type_frame, text=f"{icon} {vehicle_type.title()}", 
                         font=FONTS['card_title'],
                         foreground=COLORS['primary'],
                         background=COLORS['card_bg']).pack()
                
                ttk.Label(type_frame, text=f"{count} vehículos", 
                         font=FONTS['card_text'],
                         foreground=COLORS['text_light'],
                         background=COLORS['card_bg']).pack()
            
            for i in range(len(vehicles_by_type)):
                breakdown_grid.columnconfigure(i, weight=1)
                
        except Exception as e:
            ttk.Label(container, text=f"Error cargando métricas: {e}", 
                     foreground=COLORS['error']).pack(pady=SPACING['lg'])

    def create_kpis_tab(self, parent):
        """Crear pestaña de KPIs y estadísticas"""
        container = ttk.Frame(parent, style="TFrame")
        container.pack(fill="both", expand=True, padx=SPACING['lg'], pady=SPACING['lg'])
        
        ttk.Label(container, text="💰 KPIs y Estadísticas Avanzadas", 
                 font=(FONTS['family'], 18, "bold"),
                 foreground=COLORS['primary'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['lg']))
        
        # Selector de tipo de índice
        index_frame = ttk.LabelFrame(container, text="🎯 Tipo de Índice para Búsquedas", padding=SPACING['lg'])
        index_frame.pack(fill="x", pady=SPACING['md'])
        
        self.index_type_var = tk.StringVar(value="hash")
        index_types = [
            ("Hash", "hash", "Búsqueda ultra-rápida por clave"),
            ("B-Tree", "btree", "Búsqueda ordenada y eficiente"),
            ("GiST", "gist", "Búsqueda por similitud"),
            ("GIN", "gin", "Búsqueda de texto completo")
        ]
        
        for i, (name, value, desc) in enumerate(index_types):
            radio_frame = ttk.Frame(index_frame, style="TFrame")
            radio_frame.pack(fill="x", pady=SPACING['xs'])
            
            ttk.Radiobutton(radio_frame, text=name, variable=self.index_type_var, 
                           value=value, command=self.on_index_type_change).pack(side="left")
            ttk.Label(radio_frame, text=f" - {desc}", 
                     font=FONTS['small'],
                     foreground=COLORS['text_light']).pack(side="left")
        
        # KPIs financieros
        kpis_frame = ttk.LabelFrame(container, text="📊 KPIs Financieros", padding=SPACING['lg'])
        kpis_frame.pack(fill="x", pady=SPACING['lg'])
        
        try:
            prices = []
            
            for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
                df = self.app.csv_manager.load_vehicles_from_csv(vehicle_type)
                if not df.empty:
                    prices.extend(df['Precio'].tolist())
            
            if prices:
                avg_price = sum(prices) / len(prices)
                max_price = max(prices)
                min_price = min(prices)
                
                kpis = [
                    ("💰 Valor Total Inventario", f"${sum(prices):,.2f}", COLORS['success']),
                    ("📊 Precio Promedio", f"${avg_price:,.2f}", COLORS['primary']),
                    ("⬆️ Precio Más Alto", f"${max_price:,.2f}", COLORS['warning']),
                    ("⬇️ Precio Más Bajo", f"${min_price:,.2f}", COLORS['accent'])
                ]
                
                kpis_grid = ttk.Frame(kpis_frame, style="TFrame")
                kpis_grid.pack(fill="x")
                
                for i, (title, value, color) in enumerate(kpis):
                    kpi_frame = ttk.Frame(kpis_grid, style="Card.TFrame", padding=SPACING['md'])
                    kpi_frame.grid(row=0, column=i, padx=SPACING['sm'], pady=SPACING['sm'], sticky="nsew")
                    
                    ttk.Label(kpi_frame, text=title, 
                             font=FONTS['card_text'],
                             foreground=COLORS['text_light'],
                             background=COLORS['card_bg']).pack(anchor="w")
                    
                    ttk.Label(kpi_frame, text=value, 
                             font=(FONTS['family'], 16, "bold"),
                             foreground=color,
                             background=COLORS['card_bg']).pack(anchor="w", pady=(SPACING['xs'], 0))
                
                for i in range(4):
                    kpis_grid.columnconfigure(i, weight=1)
                    
        except Exception as e:
            ttk.Label(kpis_frame, text=f"Error calculando KPIs: {e}", 
                     foreground=COLORS['error']).pack(pady=SPACING['md'])

    def create_charts_tab(self, parent):
        """Crear pestaña de gráficos"""
        container = ttk.Frame(parent, style="TFrame")
        container.pack(fill="both", expand=True, padx=SPACING['lg'], pady=SPACING['lg'])
        
        ttk.Label(container, text="📈 Gráficos y Análisis Visual", 
                 font=(FONTS['family'], 18, "bold"),
                 foreground=COLORS['primary'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['lg']))
        
        charts_frame = ttk.LabelFrame(container, text="📊 Tipos de Gráficos Disponibles", padding=SPACING['lg'])
        charts_frame.pack(fill="x", pady=SPACING['md'])
        
        charts_grid = ttk.Frame(charts_frame, style="TFrame")
        charts_grid.pack(fill="x")
        
        chart_types = [
            ("📊 Gráfico de Barras", "bar", "Distribución por tipo de vehículo"),
            ("🥧 Gráfico Circular", "pie", "Proporción de vehículos por marca"),
            ("📈 Gráfico de Líneas", "line", "Evolución de precios por año"),
            ("🔍 Gráfico de Dispersión", "scatter", "Relación precio vs año")
        ]
        
        for i, (title, chart_type, desc) in enumerate(chart_types):
            chart_frame = ttk.Frame(charts_grid, style="Card.TFrame", padding=SPACING['md'])
            chart_frame.grid(row=0, column=i, padx=SPACING['sm'], pady=SPACING['sm'], sticky="nsew")
            
            ttk.Label(chart_frame, text=title, 
                     font=FONTS['card_title'],
                     foreground=COLORS['primary'],
                     background=COLORS['card_bg']).pack(pady=(0, SPACING['xs']))
            
            ttk.Label(chart_frame, text=desc, 
                     font=FONTS['small'],
                     foreground=COLORS['text_light'],
                     background=COLORS['card_bg'],
                     wraplength=150).pack(pady=(0, SPACING['sm']))
            
            ttk.Button(chart_frame, text="Ver Gráfico", 
                      style="Modern.TButton",
                      command=lambda ct=chart_type: self.show_chart(ct)).pack(fill="x")
        
        for i in range(4):
            charts_grid.columnconfigure(i, weight=1)
        
        # Área para mostrar gráficos
        self.chart_area = ttk.Frame(container, style="TFrame")
        self.chart_area.pack(fill="both", expand=True, pady=SPACING['lg'])

    def create_qbe_tab(self, parent):
        """Crear pestaña de Query by Example"""
        container = ttk.Frame(parent, style="TFrame")
        container.pack(fill="both", expand=True, padx=SPACING['lg'], pady=SPACING['lg'])
        
        ttk.Label(container, text="🔍 Query by Example (QBE)", 
                 font=(FONTS['family'], 18, "bold"),
                 foreground=COLORS['primary'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['lg']))
        
        ttk.Label(container, text="Escribe ejemplos de datos para encontrar vehículos similares", 
                 font=FONTS['subtitle'],
                 foreground=COLORS['text_light'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['xl']))
        
        # Formulario QBE
        qbe_frame = ttk.LabelFrame(container, text="📝 Formulario de Ejemplo", padding=SPACING['lg'])
        qbe_frame.pack(fill="x", pady=SPACING['md'])
        
        qbe_grid = ttk.Frame(qbe_frame, style="TFrame")
        qbe_grid.pack(fill="x")
        
        # Variables para QBE
        self.qbe_vars = {}
        qbe_fields = [
            ('marca', 'Marca:', 'Ej: Toyota'),
            ('modelo', 'Modelo:', 'Ej: Corolla'),
            ('año', 'Año:', 'Ej: 2020'),
            ('precio_min', 'Precio Mínimo:', 'Ej: 15000'),
            ('precio_max', 'Precio Máximo:', 'Ej: 25000'),
            ('color', 'Color:', 'Ej: Blanco')
        ]
        
        row = 0
        col = 0
        for field_name, label, placeholder in qbe_fields:
            field_frame = ttk.Frame(qbe_grid, style="TFrame")
            field_frame.grid(row=row, column=col, padx=SPACING['sm'], pady=SPACING['sm'], sticky="ew")
            
            ttk.Label(field_frame, text=label, 
                     font=FONTS['card_text']).pack(anchor="w")
            
            self.qbe_vars[field_name] = tk.StringVar()
            entry = ttk.Entry(field_frame, textvariable=self.qbe_vars[field_name], 
                             font=FONTS['normal'], width=20)
            entry.pack(fill="x", pady=(SPACING['xs'], 0))
            entry.insert(0, placeholder)
            
            col += 1
            if col >= 3:
                col = 0
                row += 1
        
        # Configurar grid
        for i in range(3):
            qbe_grid.columnconfigure(i, weight=1)
        
        # Botones de acción
        buttons_frame = ttk.Frame(qbe_frame, style="TFrame")
        buttons_frame.pack(fill="x", pady=(SPACING['lg'], 0))
        
        ttk.Button(buttons_frame, text="🔍 Ejecutar QBE", 
                  style="Success.TButton",
                  command=self.execute_qbe).pack(side="left", padx=(0, SPACING['md']))
        
        ttk.Button(buttons_frame, text="🧹 Limpiar", 
                  style="Modern.TButton",
                  command=self.clear_qbe).pack(side="left")
        
        # Área de resultados
        results_frame = ttk.LabelFrame(container, text="📋 Resultados de QBE", padding=SPACING['lg'])
        results_frame.pack(fill="both", expand=True, pady=SPACING['lg'])
        
        self.qbe_results_area = ttk.Frame(results_frame, style="TFrame")
        self.qbe_results_area.pack(fill="both", expand=True)

    def on_index_type_change(self):
        """Manejar cambio en el tipo de índice"""
        index_type = self.index_type_var.get()
        messagebox.showinfo("Tipo de Índice", 
                           f"Tipo de índice seleccionado: {index_type.upper()}\n\n"
                           f"Las búsquedas ahora usarán este método de indexación.")

    def show_chart(self, chart_type):
        """Mostrar gráfico según el tipo seleccionado"""
        # Limpiar área de gráficos
        for widget in self.chart_area.winfo_children():
            widget.destroy()
        
        try:
            # Cargar datos de transacciones
            import pandas as pd
            df_transacciones = pd.read_csv('transacciones.csv')
            
            if df_transacciones.empty:
                ttk.Label(self.chart_area, text="📊 No hay datos de transacciones para mostrar", 
                         font=FONTS['card_title'],
                         foreground=COLORS['warning']).pack(pady=SPACING['lg'])
                return
            
            # Crear gráfico según el tipo
            if chart_type == "bar":
                self._create_bar_chart(df_transacciones)
            elif chart_type == "pie":
                self._create_pie_chart(df_transacciones)
            elif chart_type == "line":
                self._create_line_chart(df_transacciones)
            elif chart_type == "scatter":
                self._create_scatter_chart(df_transacciones)
            else:
                ttk.Label(self.chart_area, text=f"📊 Gráfico de {chart_type.title()}", 
                         font=FONTS['card_title'],
                         foreground=COLORS['primary']).pack(pady=SPACING['lg'])
                
        except FileNotFoundError:
            ttk.Label(self.chart_area, text="📊 No se encontró el archivo de transacciones", 
                     font=FONTS['card_title'],
                     foreground=COLORS['warning']).pack(pady=SPACING['lg'])
        except Exception as e:
            ttk.Label(self.chart_area, text=f"Error cargando gráfico: {e}", 
                     font=FONTS['card_text'],
                     foreground=COLORS['error']).pack(pady=SPACING['lg'])

    def _create_bar_chart(self, df):
        """Crear gráfico de barras con datos de transacciones"""
        # Contenedor del gráfico
        chart_container = ttk.Frame(self.chart_area, style="Card.TFrame", padding=SPACING['lg'])
        chart_container.pack(fill="both", expand=True)
        
        ttk.Label(chart_container, text="📊 Ventas por Tipo de Vehículo", 
                 font=FONTS['card_title'],
                 foreground=COLORS['primary']).pack(pady=(0, SPACING['lg']))
        
        # Calcular datos
        ventas_por_tipo = df['Tipo_Vehiculo'].value_counts()
        
        # Crear representación visual con frames
        for vehicle_type, count in ventas_por_tipo.items():
            bar_frame = ttk.Frame(chart_container, style="TFrame")
            bar_frame.pack(fill="x", pady=SPACING['xs'])
            
            # Etiqueta del tipo
            ttk.Label(bar_frame, text=f"{vehicle_type.title()}:", 
                     font=FONTS['card_text'],
                     width=15).pack(side="left")
            
            # Barra visual
            bar_width = min(count * 20, 300)  # Máximo 300px
            bar = tk.Frame(bar_frame, bg=COLORS['primary'], height=20)
            bar.pack(side="left", fill="x", expand=True, padx=SPACING['sm'])
            bar.configure(width=bar_width)
            
            # Contador
            ttk.Label(bar_frame, text=f"{count} ventas", 
                     font=FONTS['card_text'],
                     foreground=COLORS['text_light']).pack(side="right")

    def _create_pie_chart(self, df):
        """Crear gráfico circular con distribución de montos"""
        import pandas as pd
        chart_container = ttk.Frame(self.chart_area, style="Card.TFrame", padding=SPACING['lg'])
        chart_container.pack(fill="both", expand=True)
        
        ttk.Label(chart_container, text="🥧 Distribución de Ventas por Monto", 
                 font=FONTS['card_title'],
                 foreground=COLORS['primary']).pack(pady=(0, SPACING['lg']))
        
        # Calcular rangos de precios
        df['Rango_Precio'] = pd.cut(df['Monto'], 
                                   bins=[0, 10000, 20000, 30000, 50000, float('inf')],
                                   labels=['$0-10k', '$10k-20k', '$20k-30k', '$30k-50k', '$50k+'])
        
        distribucion = df['Rango_Precio'].value_counts()
        
        # Mostrar distribución
        for rango, count in distribucion.items():
            porcentaje = (count / len(df)) * 100
            
            item_frame = ttk.Frame(chart_container, style="TFrame")
            item_frame.pack(fill="x", pady=SPACING['xs'])
            
            ttk.Label(item_frame, text=f"● {rango}:", 
                     font=FONTS['card_text'],
                     foreground=COLORS['success']).pack(side="left")
            
            ttk.Label(item_frame, text=f"{count} ventas ({porcentaje:.1f}%)", 
                     font=FONTS['card_text']).pack(side="right")

    def _create_line_chart(self, df):
        """Crear gráfico de líneas con evolución temporal"""
        import pandas as pd
        chart_container = ttk.Frame(self.chart_area, style="Card.TFrame", padding=SPACING['lg'])
        chart_container.pack(fill="both", expand=True)
        
        ttk.Label(chart_container, text="📈 Evolución de Ventas por Mes", 
                 font=FONTS['card_title'],
                 foreground=COLORS['primary']).pack(pady=(0, SPACING['lg']))
        
        # Convertir fecha y agrupar por mes
        df['Fecha'] = pd.to_datetime(df['Fecha'])
        df['Mes'] = df['Fecha'].dt.to_period('M')
        
        ventas_mensuales = df.groupby('Mes')['Monto'].sum()
        
        # Mostrar evolución
        for mes, monto in ventas_mensuales.items():
            item_frame = ttk.Frame(chart_container, style="TFrame")
            item_frame.pack(fill="x", pady=SPACING['xs'])
            
            ttk.Label(item_frame, text=f"📅 {mes}:", 
                     font=FONTS['card_text'],
                     foreground=COLORS['accent']).pack(side="left")
            
            ttk.Label(item_frame, text=f"${monto:,.2f}", 
                     font=FONTS['card_text'],
                     foreground=COLORS['success']).pack(side="right")

    def _create_scatter_chart(self, df):
        """Crear gráfico de dispersión precio vs año"""
        chart_container = ttk.Frame(self.chart_area, style="Card.TFrame", padding=SPACING['lg'])
        chart_container.pack(fill="both", expand=True)
        
        ttk.Label(chart_container, text="🔍 Relación Precio vs Año de Vehículos Vendidos", 
                 font=FONTS['card_title'],
                 foreground=COLORS['primary']).pack(pady=(0, SPACING['lg']))
        
        # Obtener datos de vehículos vendidos
        vehiculos_vendidos = []
        for _, transaccion in df.iterrows():
            try:
                vehicle_df = self.app.csv_manager.load_vehicles_from_csv(transaccion['Tipo_Vehiculo'])
                vehicle_data = vehicle_df[vehicle_df['ID'] == transaccion['ID_Vehiculo']]
                if not vehicle_data.empty:
                    vehiculos_vendidos.append({
                        'año': vehicle_data.iloc[0]['Año'],
                        'precio': vehicle_data.iloc[0]['Precio'],
                        'marca': vehicle_data.iloc[0]['Marca'],
                        'modelo': vehicle_data.iloc[0]['Modelo']
                    })
            except:
                continue
        
        if vehiculos_vendidos:
            # Mostrar puntos de datos
            for vehiculo in vehiculos_vendidos[:10]:  # Mostrar solo los primeros 10
                item_frame = ttk.Frame(chart_container, style="TFrame")
                item_frame.pack(fill="x", pady=SPACING['xs'])
                
                ttk.Label(item_frame, text=f"🔹 {vehiculo['marca']} {vehiculo['modelo']} ({vehiculo['año']}):", 
                         font=FONTS['card_text'],
                         foreground=COLORS['warning']).pack(side="left")
                
                ttk.Label(item_frame, text=f"${vehiculo['precio']:,.2f}", 
                         font=FONTS['card_text']).pack(side="right")
        else:
            ttk.Label(chart_container, text="No hay datos suficientes para el gráfico de dispersión", 
                     font=FONTS['card_text'],
                     foreground=COLORS['text_light']).pack(pady=SPACING['lg'])

    def execute_qbe(self):
        """Ejecutar Query by Example"""
        # Limpiar área de resultados
        for widget in self.qbe_results_area.winfo_children():
            widget.destroy()
        
        # Recopilar criterios de búsqueda
        criteria = {}
        for field_name, var in self.qbe_vars.items():
            value = var.get().strip()
            if value and not value.startswith('Ej:'):
                criteria[field_name] = value
        
        if not criteria:
            ttk.Label(self.qbe_results_area, text="❌ No se especificaron criterios de búsqueda", 
                     font=FONTS['card_text'],
                     foreground=COLORS['error']).pack(pady=SPACING['lg'])
            return
        
        # Ejecutar búsqueda usando filtros avanzados
        from utils_app import aplicar_filtros_avanzados
        results = aplicar_filtros_avanzados(self.app.csv_manager, criteria)
        
        # Mostrar resultados
        if results:
            ttk.Label(self.qbe_results_area, text=f"✅ {len(results)} vehículos encontrados:", 
                     font=FONTS['card_title'],
                     foreground=COLORS['success']).pack(anchor="w", pady=(0, SPACING['md']))
            
            # Crear lista de resultados
            for i, (vehicle, vehicle_type) in enumerate(results[:10]):  # Mostrar máximo 10
                result_text = f"• {vehicle['Marca']} {vehicle['Modelo']} ({vehicle['Año']}) - ${vehicle['Precio']:,.0f} - {vehicle_type}"
                ttk.Label(self.qbe_results_area, text=result_text, 
                         font=FONTS['card_text'],
                         foreground=COLORS['text'],
                         background=COLORS['bg']).pack(anchor="w")
            
            if len(results) > 10:
                ttk.Label(self.qbe_results_area, text=f"... y {len(results) - 10} más", 
                         font=FONTS['small'],
                         foreground=COLORS['text_muted']).pack(anchor="w")
        else:
            ttk.Label(self.qbe_results_area, text="❌ No se encontraron vehículos con los criterios especificados", 
                     font=FONTS['card_text'],
                     foreground=COLORS['error']).pack(pady=SPACING['lg'])

    def clear_qbe(self):
        """Limpiar formulario QBE"""
        for field_name, var in self.qbe_vars.items():
            var.set("") 