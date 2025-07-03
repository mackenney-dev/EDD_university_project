"""
Utilidades de la aplicación ChileAutos
Funciones para búsqueda hash, registro de transacciones y paneles del dashboard
"""
import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from datetime import datetime
import csv
import os
from src.config import FONTS, COLORS, SPACING


def buscar_vehiculos_hash(csv_manager, term):
    """Búsqueda hash rápida por marca o modelo en todos los tipos de vehículos"""
    results = []
    for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
        try:
            df = csv_manager.load_vehicles_from_csv(vehicle_type)
            if df.empty:
                continue
                
            # Crear índices hash para búsqueda rápida
            marca_hash = {}
            modelo_hash = {}
            
            for _, row in df.iterrows():
                marca_lower = str(row['Marca']).lower()
                modelo_lower = str(row['Modelo']).lower()
                
                if marca_lower not in marca_hash:
                    marca_hash[marca_lower] = []
                marca_hash[marca_lower].append(row)
                
                if modelo_lower not in modelo_hash:
                    modelo_hash[modelo_lower] = []
                modelo_hash[modelo_lower].append(row)
            
            # Buscar por término
            if term:
                term_lower = term.lower()
                filtered = []
                
                # Buscar en marcas
                for marca, vehicles in marca_hash.items():
                    if term_lower in marca:
                        filtered.extend(vehicles)
                
                # Buscar en modelos
                for modelo, vehicles in modelo_hash.items():
                    if term_lower in modelo:
                        filtered.extend(vehicles)
                
                # Eliminar duplicados
                seen_ids = set()
                unique_filtered = []
                for vehicle in filtered:
                    if vehicle['ID'] not in seen_ids:
                        unique_filtered.append(vehicle)
                        seen_ids.add(vehicle['ID'])
                
                filtered = unique_filtered
            else:
                # Si no hay término, devolver todos
                filtered = [row for _, row in df.iterrows()]
            
            # Agregar resultados con tipo de vehículo
            for vehicle in filtered:
                results.append((vehicle, vehicle_type))
                
        except Exception as e:
            print(f"Error buscando en {vehicle_type}: {e}")
            continue
    
    return results


def aplicar_filtros_avanzados(csv_manager, filtros):
    """Aplicar filtros avanzados usando hash para búsqueda eficiente"""
    results = []
    
    for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
        try:
            df = csv_manager.load_vehicles_from_csv(vehicle_type)
            if df.empty:
                continue
            
            # Aplicar filtros básicos (comunes a todos los vehículos)
            filtered_df = df.copy()
            
            if filtros.get('marca') and filtros['marca'].strip():
                marca_filter = filtros['marca'].strip().lower()
                filtered_df = filtered_df[
                    filtered_df['Marca'].str.lower().str.contains(marca_filter, na=False)
                ]
            
            if filtros.get('modelo') and filtros['modelo'].strip():
                modelo_filter = filtros['modelo'].strip().lower()
                filtered_df = filtered_df[
                    filtered_df['Modelo'].str.lower().str.contains(modelo_filter, na=False)
                ]
            
            if filtros.get('año_desde') and filtros['año_desde'].strip():
                try:
                    año_desde = int(filtros['año_desde'])
                    filtered_df = filtered_df[filtered_df['Año'] >= año_desde]
                except ValueError:
                    pass
            
            if filtros.get('año_hasta') and filtros['año_hasta'].strip():
                try:
                    año_hasta = int(filtros['año_hasta'])
                    filtered_df = filtered_df[filtered_df['Año'] <= año_hasta]
                except ValueError:
                    pass
            
            if filtros.get('precio_min') and filtros['precio_min'].strip():
                try:
                    precio_min = float(filtros['precio_min'])
                    filtered_df = filtered_df[filtered_df['Precio'] >= precio_min]
                except ValueError:
                    pass
            
            if filtros.get('precio_max') and filtros['precio_max'].strip():
                try:
                    precio_max = float(filtros['precio_max'])
                    filtered_df = filtered_df[filtered_df['Precio'] <= precio_max]
                except ValueError:
                    pass
            
            if filtros.get('color') and filtros['color'].strip():
                color_filter = filtros['color'].strip().lower()
                filtered_df = filtered_df[
                    filtered_df['Color'].str.lower().str.contains(color_filter, na=False)
                ]
            
            # Aplicar filtros específicos por tipo de vehículo
            if vehicle_type == 'automoviles':
                if filtros.get('combustible') and filtros['combustible'].strip():
                    combustible_filter = filtros['combustible'].strip()
                    if 'Combustible' in filtered_df.columns:
                        filtered_df = filtered_df[filtered_df['Combustible'] == combustible_filter]
                
                if filtros.get('puertas') and filtros['puertas'].strip():
                    try:
                        puertas = int(filtros['puertas'])
                        if 'Puertas' in filtered_df.columns:
                            filtered_df = filtered_df[filtered_df['Puertas'] == puertas]
                    except ValueError:
                        pass
            
            elif vehicle_type == 'motocicletas':
                if filtros.get('cilindrada_min') and filtros['cilindrada_min'].strip():
                    try:
                        cilindrada_min = int(filtros['cilindrada_min'])
                        if 'Cilindrada' in filtered_df.columns:
                            filtered_df = filtered_df[filtered_df['Cilindrada'] >= cilindrada_min]
                    except ValueError:
                        pass
                
                if filtros.get('cilindrada_max') and filtros['cilindrada_max'].strip():
                    try:
                        cilindrada_max = int(filtros['cilindrada_max'])
                        if 'Cilindrada' in filtered_df.columns:
                            filtered_df = filtered_df[filtered_df['Cilindrada'] <= cilindrada_max]
                    except ValueError:
                        pass
            
            elif vehicle_type == 'camiones':
                if filtros.get('carga_min') and filtros['carga_min'].strip():
                    try:
                        carga_min = float(filtros['carga_min'])
                        if 'Carga_kg' in filtered_df.columns:
                            filtered_df = filtered_df[filtered_df['Carga_kg'] >= carga_min]
                    except ValueError:
                        pass
                
                if filtros.get('carga_max') and filtros['carga_max'].strip():
                    try:
                        carga_max = float(filtros['carga_max'])
                        if 'Carga_kg' in filtered_df.columns:
                            filtered_df = filtered_df[filtered_df['Carga_kg'] <= carga_max]
                    except ValueError:
                        pass
                
                if filtros.get('ejes') and filtros['ejes'].strip():
                    try:
                        ejes = int(filtros['ejes'])
                        if 'Ejes' in filtered_df.columns:
                            filtered_df = filtered_df[filtered_df['Ejes'] == ejes]
                    except ValueError:
                        pass
            
            # Agregar resultados filtrados
            for _, vehicle in filtered_df.iterrows():
                results.append((vehicle, vehicle_type))
                
        except Exception as e:
            print(f"Error aplicando filtros en {vehicle_type}: {e}")
            continue
    
    return results


def registrar_transaccion(app, vehicle_id, vehicle_type, tipo='compra'):
    """Registrar transacción en el CSV de transacciones"""
    try:
        # Generar ID único para la transacción
        try:
            df = pd.read_csv('transacciones.csv')
            if df.empty or len(df) == 0:
                nuevo_id = 1
            else:
                df['ID_Transaccion'] = pd.to_numeric(df['ID_Transaccion'], errors='coerce')
                df = df.dropna(subset=['ID_Transaccion'])
                if len(df) == 0:
                    nuevo_id = 1
                else:
                    nuevo_id = int(df['ID_Transaccion'].max()) + 1
        except (FileNotFoundError, KeyError, ValueError):
            nuevo_id = 1
        
        # Obtener información del vehículo
        vehicle_df = app.csv_manager.load_vehicles_from_csv(vehicle_type)
        vehicle_data = vehicle_df[vehicle_df['ID'] == vehicle_id].iloc[0]
        
        # Preparar datos de la transacción
        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cliente_id = app.current_user['user_id'] if app.current_user else ""
        empleado_id = app.current_user['user_id'] if app.current_user and app.user_type == "empleado" else ""
        monto = float(vehicle_data['Precio'])
        comision = monto * 0.05 if app.user_type == "empleado" else 0.0
        
        nueva_transaccion = [
            nuevo_id,
            fecha_actual,
            tipo,
            vehicle_id,
            vehicle_type,
            cliente_id,
            empleado_id,
            monto,
            comision
        ]
        
        # Escribir al CSV
        if not os.path.exists('transacciones.csv') or os.path.getsize('transacciones.csv') == 0:
            with open('transacciones.csv', 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['ID_Transaccion', 'Fecha', 'Tipo', 'ID_Vehiculo', 'Tipo_Vehiculo', 
                               'ID_Cliente', 'ID_Empleado', 'Monto', 'Comision_Empleado'])
                writer.writerow(nueva_transaccion)
        else:
            with open('transacciones.csv', 'a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(nueva_transaccion)
        
        # Actualizar disponibilidad del vehículo
        app.csv_manager.update_vehicle_availability(vehicle_id, vehicle_type, False)
        
        return True
        
    except Exception as e:
        print(f"Error registrando transacción: {e}")
        return False


def obtener_paneles_dashboard(app, dashboard_frame):
    """Crear paneles del dashboard administrativo usando el nuevo módulo"""
    from src.config import FONTS, COLORS, SPACING
    
    try:
        # Importar el nuevo módulo de dashboard
        from dashboard_utils import create_dashboard_components, get_dashboard_data
        
        # Crear componentes del dashboard
        components = create_dashboard_components(app.csv_manager)
        
        # Obtener datos del dashboard
        dashboard_data = get_dashboard_data(app.csv_manager)
        
        # Contenedor principal del dashboard
        dashboard_container = ttk.Frame(dashboard_frame, style="TFrame")
        dashboard_container.pack(fill="both", expand=True, padx=SPACING['lg'], pady=SPACING['lg'])
        
        # Título del dashboard
        title_frame = ttk.Frame(dashboard_container, style="TFrame")
        title_frame.pack(fill="x", pady=(0, SPACING['xl']))
        
        ttk.Label(title_frame, text="📊 DASHBOARD FINANCIERO AVANZADO", 
                 font=(FONTS['family'], 24, "bold"),
                 foreground=COLORS['primary'],
                 background=COLORS['bg']).pack()
        
        ttk.Label(title_frame, text="Panel de control y análisis financiero con módulos avanzados", 
                 font=FONTS['subtitle'],
                 foreground=COLORS['text_light'],
                 background=COLORS['bg']).pack()
        
        # Grid de paneles (2x2)
        panels_grid = ttk.Frame(dashboard_container, style="TFrame")
        panels_grid.pack(fill="both", expand=True)
        
        # Panel 1: Métricas Principales
        panel_metricas = ttk.LabelFrame(panels_grid, text="📊 Métricas Principales", padding=SPACING['lg'])
        panel_metricas.grid(row=0, column=0, sticky="nsew", padx=SPACING['md'], pady=SPACING['md'])
        
        basic_metrics = dashboard_data['basic_metrics']
        
        ttk.Label(panel_metricas, text=f"🚗 Total Vehículos: {basic_metrics['total_vehicles']}", 
                 font=FONTS['card_title']).pack(anchor="w", pady=SPACING['xs'])
        ttk.Label(panel_metricas, text=f"💰 Valor Total: ${basic_metrics['total_value']:,.2f}", 
                 font=FONTS['card_title']).pack(anchor="w", pady=SPACING['xs'])
        ttk.Label(panel_metricas, text=f"📈 Precio Promedio: ${basic_metrics['avg_price']:,.2f}", 
                 font=FONTS['card_title']).pack(anchor="w", pady=SPACING['xs'])
        
        # Panel 2: KPIs Financieros
        panel_kpis = ttk.LabelFrame(panels_grid, text="💰 KPIs Financieros", padding=SPACING['lg'])
        panel_kpis.grid(row=0, column=1, sticky="nsew", padx=SPACING['md'], pady=SPACING['md'])
        
        financial_kpis = dashboard_data['financial_kpis']
        if financial_kpis:
            ttk.Label(panel_kpis, text=f"⬆️ Precio Más Alto: ${financial_kpis['max_price']:,.2f}", 
                     font=FONTS['card_title']).pack(anchor="w", pady=SPACING['xs'])
            ttk.Label(panel_kpis, text=f"⬇️ Precio Más Bajo: ${financial_kpis['min_price']:,.2f}", 
                     font=FONTS['card_title']).pack(anchor="w", pady=SPACING['xs'])
            ttk.Label(panel_kpis, text=f"📊 Rango: ${financial_kpis['price_range']:,.2f}", 
                     font=FONTS['card_title']).pack(anchor="w", pady=SPACING['xs'])
        
        # Panel 3: Administración
        panel_admin = ttk.LabelFrame(panels_grid, text="🔧 Administración", padding=SPACING['lg'])
        panel_admin.grid(row=1, column=0, sticky="nsew", padx=SPACING['md'], pady=SPACING['md'])
        
        if app.admin_modules:
            btn_vehicles = ttk.Button(panel_admin, text="🚗 Administrar Vehículos", 
                                     style="Primary.TButton",
                                     command=app.admin_modules.show_admin_vehicles)
            btn_vehicles.pack(fill="x", pady=SPACING['sm'])
            
            btn_dashboard = ttk.Button(panel_admin, text="📊 Dashboard Completo", 
                                      style="Warning.TButton",
                                      command=app.admin_modules.show_admin_dashboard)
            btn_dashboard.pack(fill="x", pady=SPACING['sm'])
        else:
            ttk.Label(panel_admin, text="⚠️ Módulos administrativos no disponibles", 
                     foreground=COLORS['warning']).pack(pady=SPACING['md'])
        
        # Panel 4: Búsqueda Avanzada
        panel_busqueda = ttk.LabelFrame(panels_grid, text="🔍 Búsqueda Avanzada", padding=SPACING['lg'])
        panel_busqueda.grid(row=1, column=1, sticky="nsew", padx=SPACING['md'], pady=SPACING['md'])
        
        # Selector de tipo de índice
        ttk.Label(panel_busqueda, text="Tipo de índice:", 
                 font=FONTS['card_text']).pack(anchor="w", pady=(0, SPACING['xs']))
        
        index_var = tk.StringVar(value="hash")
        index_combo = ttk.Combobox(panel_busqueda, textvariable=index_var, 
                                  values=["hash", "btree", "gist", "gin"], 
                                  state="readonly", width=15)
        index_combo.pack(fill="x", pady=(0, SPACING['sm']))
        
        # Campo de búsqueda
        ttk.Label(panel_busqueda, text="Búsqueda por marca/modelo:", 
                 font=FONTS['card_text']).pack(anchor="w", pady=(0, SPACING['xs']))
        
        query_var = tk.StringVar()
        query_entry = ttk.Entry(panel_busqueda, textvariable=query_var, font=FONTS['normal'])
        query_entry.pack(fill="x", pady=(0, SPACING['sm']))
        
        # Frame para resultados
        results_frame = ttk.Frame(panel_busqueda, style="TFrame")
        results_frame.pack(fill="x", pady=SPACING['sm'])
        
        def do_admin_query():
            term = query_var.get().strip().lower()
            if not term:
                return
            
            # Actualizar tipo de índice
            components['index_manager'].set_index_type(index_var.get())
            
            # Limpiar resultados anteriores
            for widget in results_frame.winfo_children():
                widget.destroy()
            
            # Realizar búsqueda
            results = buscar_vehiculos_hash(app.csv_manager, term)
            
            if results:
                ttk.Label(results_frame, text=f"✅ {len(results)} resultado(s) encontrado(s):", 
                         font=FONTS['card_text']).pack(anchor="w")
                
                # Mostrar primeros 3 resultados
                for i, (vehicle, vehicle_type) in enumerate(results[:3]):
                    result_text = f"• {vehicle['Marca']} {vehicle['Modelo']} ({vehicle['Año']}) - ${vehicle['Precio']:,.0f}"
                    ttk.Label(results_frame, text=result_text, 
                             font=FONTS['small'],
                             foreground=COLORS['text_light']).pack(anchor="w")
                
                if len(results) > 3:
                    ttk.Label(results_frame, text=f"... y {len(results) - 3} más", 
                             font=FONTS['small'],
                             foreground=COLORS['text_muted']).pack(anchor="w")
            else:
                ttk.Label(results_frame, text="❌ No se encontraron resultados", 
                         font=FONTS['card_text'],
                         foreground=COLORS['error']).pack(anchor="w")
        
        ttk.Button(panel_busqueda, text="🔍 Buscar", 
                   style="Success.TButton",
                   command=do_admin_query).pack(fill="x", pady=SPACING['sm'])
        
        # Configurar grid responsive
        panels_grid.columnconfigure(0, weight=1)
        panels_grid.columnconfigure(1, weight=1)
        panels_grid.rowconfigure(0, weight=1)
        panels_grid.rowconfigure(1, weight=1)
        
    except ImportError:
        # Fallback si no se puede importar el nuevo módulo
        ttk.Label(dashboard_frame, text="⚠️ Módulo de dashboard no disponible", 
                 font=FONTS['card_title'],
                 foreground=COLORS['warning']).pack(pady=SPACING['lg'])
    except Exception as e:
        ttk.Label(dashboard_frame, text=f"Error cargando dashboard: {e}", 
                 font=FONTS['card_text'],
                 foreground=COLORS['error']).pack(pady=SPACING['lg'])


def crear_filtros_avanzados(parent, vehicle_type, on_filter_change):
    """Crear interfaz de filtros avanzados según el tipo de vehículo"""
    from src.config import FONTS, COLORS, SPACING
    
    # Frame principal de filtros
    filters_frame = ttk.LabelFrame(parent, text="🔍 Filtros Avanzados", padding=SPACING['lg'])
    filters_frame.pack(fill="x", pady=SPACING['md'])
    
    # Variables para los filtros
    filtros_vars = {}
    
    # Grid para organizar los filtros
    filters_grid = ttk.Frame(filters_frame, style="TFrame")
    filters_grid.pack(fill="x")
    
    # Filtros básicos (comunes a todos los vehículos)
    row = 0
    
    # Marca
    ttk.Label(filters_grid, text="Marca:", font=FONTS['card_text']).grid(row=row, column=0, sticky="w", padx=(0, SPACING['sm']))
    filtros_vars['marca'] = tk.StringVar()
    ttk.Entry(filters_grid, textvariable=filtros_vars['marca'], width=15).grid(row=row, column=1, padx=SPACING['sm'])
    
    # Modelo
    ttk.Label(filters_grid, text="Modelo:", font=FONTS['card_text']).grid(row=row, column=2, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
    filtros_vars['modelo'] = tk.StringVar()
    ttk.Entry(filters_grid, textvariable=filtros_vars['modelo'], width=15).grid(row=row, column=3, padx=SPACING['sm'])
    
    # Color
    ttk.Label(filters_grid, text="Color:", font=FONTS['card_text']).grid(row=row, column=4, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
    filtros_vars['color'] = tk.StringVar()
    ttk.Entry(filters_grid, textvariable=filtros_vars['color'], width=15).grid(row=row, column=5, padx=SPACING['sm'])
    
    row += 1
    
    # Año desde/hasta
    ttk.Label(filters_grid, text="Año desde:", font=FONTS['card_text']).grid(row=row, column=0, sticky="w", padx=(0, SPACING['sm']))
    filtros_vars['año_desde'] = tk.StringVar()
    ttk.Entry(filters_grid, textvariable=filtros_vars['año_desde'], width=10).grid(row=row, column=1, padx=SPACING['sm'])
    
    ttk.Label(filters_grid, text="Año hasta:", font=FONTS['card_text']).grid(row=row, column=2, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
    filtros_vars['año_hasta'] = tk.StringVar()
    ttk.Entry(filters_grid, textvariable=filtros_vars['año_hasta'], width=10).grid(row=row, column=3, padx=SPACING['sm'])
    
    # Precio min/max
    ttk.Label(filters_grid, text="Precio min:", font=FONTS['card_text']).grid(row=row, column=4, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
    filtros_vars['precio_min'] = tk.StringVar()
    ttk.Entry(filters_grid, textvariable=filtros_vars['precio_min'], width=12).grid(row=row, column=5, padx=SPACING['sm'])
    
    row += 1
    
    ttk.Label(filters_grid, text="Precio max:", font=FONTS['card_text']).grid(row=row, column=0, sticky="w", padx=(0, SPACING['sm']))
    filtros_vars['precio_max'] = tk.StringVar()
    ttk.Entry(filters_grid, textvariable=filtros_vars['precio_max'], width=12).grid(row=row, column=1, padx=SPACING['sm'])
    
    # Filtros específicos por tipo de vehículo
    if vehicle_type == 'automoviles':
        ttk.Label(filters_grid, text="Combustible:", font=FONTS['card_text']).grid(row=row, column=2, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
        filtros_vars['combustible'] = tk.StringVar()
        combustible_combo = ttk.Combobox(filters_grid, textvariable=filtros_vars['combustible'], 
                                        values=['Gasolina', 'Diesel', 'Híbrido', 'Eléctrico'], width=12)
        combustible_combo.grid(row=row, column=3, padx=SPACING['sm'])
        
        ttk.Label(filters_grid, text="Puertas:", font=FONTS['card_text']).grid(row=row, column=4, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
        filtros_vars['puertas'] = tk.StringVar()
        ttk.Entry(filters_grid, textvariable=filtros_vars['puertas'], width=8).grid(row=row, column=5, padx=SPACING['sm'])
        
    elif vehicle_type == 'motocicletas':
        ttk.Label(filters_grid, text="Cilindrada min:", font=FONTS['card_text']).grid(row=row, column=2, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
        filtros_vars['cilindrada_min'] = tk.StringVar()
        ttk.Entry(filters_grid, textvariable=filtros_vars['cilindrada_min'], width=10).grid(row=row, column=3, padx=SPACING['sm'])
        
        ttk.Label(filters_grid, text="Cilindrada max:", font=FONTS['card_text']).grid(row=row, column=4, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
        filtros_vars['cilindrada_max'] = tk.StringVar()
        ttk.Entry(filters_grid, textvariable=filtros_vars['cilindrada_max'], width=10).grid(row=row, column=5, padx=SPACING['sm'])
        
    elif vehicle_type == 'camiones':
        ttk.Label(filters_grid, text="Carga min (kg):", font=FONTS['card_text']).grid(row=row, column=2, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
        filtros_vars['carga_min'] = tk.StringVar()
        ttk.Entry(filters_grid, textvariable=filtros_vars['carga_min'], width=10).grid(row=row, column=3, padx=SPACING['sm'])
        
        ttk.Label(filters_grid, text="Carga max (kg):", font=FONTS['card_text']).grid(row=row, column=4, sticky="w", padx=(SPACING['lg'], SPACING['sm']))
        filtros_vars['carga_max'] = tk.StringVar()
        ttk.Entry(filters_grid, textvariable=filtros_vars['carga_max'], width=10).grid(row=row, column=5, padx=SPACING['sm'])
        
        row += 1
        ttk.Label(filters_grid, text="Ejes:", font=FONTS['card_text']).grid(row=row, column=0, sticky="w", padx=(0, SPACING['sm']))
        filtros_vars['ejes'] = tk.StringVar()
        ttk.Entry(filters_grid, textvariable=filtros_vars['ejes'], width=8).grid(row=row, column=1, padx=SPACING['sm'])
    
    # Botones de acción
    buttons_frame = ttk.Frame(filters_frame, style="TFrame")
    buttons_frame.pack(fill="x", pady=(SPACING['lg'], 0))
    
    def aplicar_filtros():
        # Recopilar filtros no vacíos
        filtros_aplicar = {}
        for key, var in filtros_vars.items():
            value = var.get().strip()
            if value:  # Solo incluir filtros no vacíos
                filtros_aplicar[key] = value
        
        # Llamar función de callback
        on_filter_change(filtros_aplicar)
    
    def limpiar_filtros():
        for var in filtros_vars.values():
            var.set("")
        on_filter_change({})  # Aplicar sin filtros
    
    ttk.Button(buttons_frame, text="🔍 Aplicar Filtros", 
               style="Success.TButton",
               command=aplicar_filtros).pack(side="left", padx=(0, SPACING['md']))
    
    ttk.Button(buttons_frame, text="🧹 Limpiar Filtros", 
               style="Modern.TButton",
               command=limpiar_filtros).pack(side="left")
    
    return filtros_vars 