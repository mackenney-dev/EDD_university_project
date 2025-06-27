import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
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

from datetime import datetime, timedelta
import hashlib
from typing import Dict, List, Any


class AdminModules:
    """Módulos de funcionalidades para el administrador."""
    
    def __init__(self, app):
        """
        Inicializar módulos de administrador.
        
        Args:
            app: Instancia de la aplicación principal ChileAutosApp
        """
        self.app = app
        
        # Asegurar que las propiedades necesarias están disponibles
        if hasattr(app, 'csv_files'):
            self.csv_files = app.csv_files
        else:
            # Fallback en caso de que csv_files no esté inicializado
            self.csv_files = {
                'automoviles': 'automoviles.csv',
                'motocicletas': 'motocicletas.csv',
                'camiones': 'camiones.csv',
                'clientes_auth': 'clientes_auth.csv',
                'empleados_auth': 'empleados_auth.csv',
                'administradores_auth': 'administradores_auth.csv',
                'transacciones': 'transacciones.csv'
            }
            
        self.font_family = getattr(app, 'font_family', 'Arial')
        self.primary_color = getattr(app, 'primary_color', '#007eaa')
        self.accent_color = getattr(app, 'accent_color', '#00b4d8')
        self.bg_color = getattr(app, 'bg_color', 'white')
        self.text_color = getattr(app, 'text_color', '#121212')
        self.gray_text = getattr(app, 'gray_text', '#555555')

    def hash_password(self, password: str) -> str:
        """Crear hash de la contraseña"""
        return hashlib.sha256(password.encode()).hexdigest()

    # ==================== ADMINISTRACIÓN DE VEHÍCULOS ====================
    
    def show_admin_vehicles(self):
        """Mostrar administración de vehículos"""
        self.app.clear_content()
        
        # Contenedor principal
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.app.show_admin_menu)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text="🚗 Administración de Vehículos", 
                             font=(self.font_family, 24, "bold"), foreground=self.text_color)
        title_lbl.pack(side="left", padx=(20, 0))

        # Panel de botones de acción
        actions_frame = ttk.Frame(main_container, style="TFrame")
        actions_frame.pack(fill="x", pady=(0, 20))

        btn_add_vehicle = ttk.Button(actions_frame, text="➕ Agregar Vehículo", style="Button.TButton",
                                    command=self.show_add_vehicle_form)
        btn_add_vehicle.pack(side="left", padx=(0, 10))

        btn_refresh = ttk.Button(actions_frame, text="🔄 Refrescar", style="Button.TButton",
                                command=lambda: self.show_admin_vehicles())
        btn_refresh.pack(side="left", padx=(0, 10))

        # Selector de tipo de vehículo
        ttk.Label(actions_frame, text="Tipo:").pack(side="left", padx=(20, 5))
        self.vehicle_type_var = tk.StringVar(value="automoviles")
        type_combo = ttk.Combobox(actions_frame, textvariable=self.vehicle_type_var, 
                                 values=["automoviles", "motocicletas", "camiones"], 
                                 state="readonly", width=12)
        type_combo.pack(side="left", padx=(0, 10))
        type_combo.bind("<<ComboboxSelected>>", lambda e: self.load_vehicles_table())

        # Tabla de vehículos
        self.create_vehicles_table(main_container)
        self.load_vehicles_table()

    def create_vehicles_table(self, parent):
        """Crear tabla de vehículos con scrollbar"""
        # Frame para la tabla
        table_frame = ttk.Frame(parent, style="TFrame")
        table_frame.pack(fill="both", expand=True)

        # Crear Treeview
        columns = ("ID", "Marca", "Modelo", "Año", "Color", "Precio", "Específico", "Disponible")
        self.vehicles_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)

        # Configurar columnas
        self.vehicles_tree.heading("ID", text="ID")
        self.vehicles_tree.heading("Marca", text="Marca")
        self.vehicles_tree.heading("Modelo", text="Modelo")
        self.vehicles_tree.heading("Año", text="Año")
        self.vehicles_tree.heading("Color", text="Color")
        self.vehicles_tree.heading("Precio", text="Precio")
        self.vehicles_tree.heading("Específico", text="Específico")
        self.vehicles_tree.heading("Disponible", text="Disponible")

        # Configurar ancho de columnas
        self.vehicles_tree.column("ID", width=50)
        self.vehicles_tree.column("Marca", width=100)
        self.vehicles_tree.column("Modelo", width=120)
        self.vehicles_tree.column("Año", width=80)
        self.vehicles_tree.column("Color", width=80)
        self.vehicles_tree.column("Precio", width=100)
        self.vehicles_tree.column("Específico", width=150)
        self.vehicles_tree.column("Disponible", width=80)

        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.vehicles_tree.yview)
        self.vehicles_tree.configure(yscrollcommand=scrollbar.set)

        # Pack table y scrollbar
        self.vehicles_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bind double-click para editar
        self.vehicles_tree.bind("<Double-1>", self.edit_vehicle)

        # Menú contextual
        self.create_vehicles_context_menu()

    def create_vehicles_context_menu(self):
        """Crear menú contextual para la tabla de vehículos"""
        self.vehicles_context_menu = tk.Menu(self.app, tearoff=0)
        self.vehicles_context_menu.add_command(label="✏️ Editar", command=self.edit_selected_vehicle)
        self.vehicles_context_menu.add_command(label="🗑️ Eliminar", command=self.delete_selected_vehicle)
        self.vehicles_context_menu.add_separator()
        self.vehicles_context_menu.add_command(label="👁️ Ver Detalles", command=self.view_vehicle_details)

        self.vehicles_tree.bind("<Button-3>", self.show_vehicles_context_menu)

    def show_vehicles_context_menu(self, event):
        """Mostrar menú contextual de vehículos"""
        try:
            self.vehicles_context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.vehicles_context_menu.grab_release()

    def load_vehicles_table(self):
        """Cargar datos de vehículos en la tabla"""
        # Limpiar tabla
        for item in self.vehicles_tree.get_children():
            self.vehicles_tree.delete(item)

        vehicle_type = self.vehicle_type_var.get()
        
        try:
            df = pd.read_csv(self.csv_files[vehicle_type])
            
            for _, vehicle in df.iterrows():
                # Determinar información específica según el tipo
                if vehicle_type == "automoviles":
                    specific_info = f"Puertas: {vehicle['Puertas']}, {vehicle['Combustible']}"
                elif vehicle_type == "motocicletas":
                    specific_info = f"{vehicle['Cilindrada']}cc, {vehicle['Manubrio']}"
                elif vehicle_type == "camiones":
                    specific_info = f"{vehicle['Carga_kg']}kg, {vehicle['Ejes']} ejes"
                
                disponible = "Sí" if vehicle['Disponible'] else "No"
                
                self.vehicles_tree.insert("", "end", values=(
                    vehicle['ID'],
                    vehicle['Marca'],
                    vehicle['Modelo'],
                    vehicle['Año'],
                    vehicle['Color'],
                    f"${vehicle['Precio']:,.2f}",
                    specific_info,
                    disponible
                ))
                
        except FileNotFoundError:
            messagebox.showerror("Error", f"No se encontró el archivo {vehicle_type}.csv")
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar vehículos: {e}")

    def show_add_vehicle_form(self):
        """Mostrar formulario para agregar vehículo"""
        self.show_vehicle_form(mode="add")

    def edit_vehicle(self, event):
        """Editar vehículo seleccionado (doble click)"""
        self.edit_selected_vehicle()

    def edit_selected_vehicle(self):
        """Editar vehículo seleccionado"""
        selection = self.vehicles_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un vehículo para editar.")
            return
        
        vehicle_id = self.vehicles_tree.item(selection[0])['values'][0]
        self.show_vehicle_form(mode="edit", vehicle_id=vehicle_id)

    def delete_selected_vehicle(self):
        """Eliminar vehículo seleccionado"""
        selection = self.vehicles_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un vehículo para eliminar.")
            return
        
        vehicle_values = self.vehicles_tree.item(selection[0])['values']
        vehicle_id = vehicle_values[0]
        vehicle_info = f"{vehicle_values[1]} {vehicle_values[2]} ({vehicle_values[3]})"
        
        result = messagebox.askyesno("Confirmar Eliminación", 
                                   f"¿Está seguro de que desea eliminar el vehículo?\n\n{vehicle_info}")
        
        if result:
            try:
                vehicle_type = self.vehicle_type_var.get()
                df = pd.read_csv(self.csv_files[vehicle_type])
                df = df[df['ID'] != vehicle_id]
                df.to_csv(self.csv_files[vehicle_type], index=False)
                
                messagebox.showinfo("Éxito", "Vehículo eliminado correctamente.")
                self.load_vehicles_table()
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al eliminar vehículo: {e}")

    def view_vehicle_details(self):
        """Ver detalles del vehículo seleccionado"""
        selection = self.vehicles_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un vehículo para ver detalles.")
            return
        
        vehicle_values = self.vehicles_tree.item(selection[0])['values']
        details = f"""
Detalles del Vehículo:
===================
ID: {vehicle_values[0]}
Marca: {vehicle_values[1]}
Modelo: {vehicle_values[2]}
Año: {vehicle_values[3]}
Color: {vehicle_values[4]}
Precio: {vehicle_values[5]}
Específico: {vehicle_values[6]}
Disponible: {vehicle_values[7]}
        """
        
        messagebox.showinfo("Detalles del Vehículo", details)

    def show_vehicle_form(self, mode="add", vehicle_id=None):
        """Mostrar formulario de vehículo (agregar/editar)"""
        form_window = tk.Toplevel(self.app)
        title = "Agregar Vehículo" if mode == "add" else "Editar Vehículo"
        form_window.title(title)
        form_window.geometry("500x600")
        form_window.configure(bg=self.bg_color)
        form_window.transient(self.app)
        form_window.grab_set()

        # Centrar ventana
        form_window.geometry("+{}+{}".format(
            int(self.app.winfo_x() + self.app.winfo_width()/2 - 250),
            int(self.app.winfo_y() + self.app.winfo_height()/2 - 300)
        ))

        # Frame principal
        main_frame = ttk.Frame(form_window, padding=20)
        main_frame.pack(fill="both", expand=True)

        # Título
        ttk.Label(main_frame, text=title, font=(self.font_family, 16, "bold")).pack(pady=(0, 20))

        # Tipo de vehículo
        ttk.Label(main_frame, text="Tipo de Vehículo:", font=(self.font_family, 12)).pack(anchor="w")
        vehicle_type_var = tk.StringVar(value=self.vehicle_type_var.get())
        type_combo = ttk.Combobox(main_frame, textvariable=vehicle_type_var, 
                                 values=["automoviles", "motocicletas", "camiones"], 
                                 state="readonly")
        type_combo.pack(fill="x", pady=(5, 15))

        # Campos comunes
        ttk.Label(main_frame, text="ID:", font=(self.font_family, 12)).pack(anchor="w")
        id_var = tk.StringVar()
        id_entry = ttk.Entry(main_frame, textvariable=id_var)
        id_entry.pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Marca:", font=(self.font_family, 12)).pack(anchor="w")
        marca_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=marca_var).pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Modelo:", font=(self.font_family, 12)).pack(anchor="w")
        modelo_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=modelo_var).pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Año:", font=(self.font_family, 12)).pack(anchor="w")
        año_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=año_var).pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Color:", font=(self.font_family, 12)).pack(anchor="w")
        color_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=color_var).pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Precio:", font=(self.font_family, 12)).pack(anchor="w")
        precio_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=precio_var).pack(fill="x", pady=(5, 15))

        # Frame para campos específicos
        specific_frame = ttk.Frame(main_frame)
        specific_frame.pack(fill="x", pady=(10, 15))

        # Variables para campos específicos
        puertas_var = tk.StringVar()
        combustible_var = tk.StringVar()
        cilindrada_var = tk.StringVar()
        manubrio_var = tk.StringVar()
        carga_var = tk.StringVar()
        ejes_var = tk.StringVar()

        def update_specific_fields():
            """Actualizar campos específicos según el tipo"""
            for widget in specific_frame.winfo_children():
                widget.destroy()
                
            v_type = vehicle_type_var.get()
            
            if v_type == "automoviles":
                ttk.Label(specific_frame, text="Número de Puertas:", font=(self.font_family, 12)).pack(anchor="w")
                ttk.Entry(specific_frame, textvariable=puertas_var).pack(fill="x", pady=(5, 10))
                
                ttk.Label(specific_frame, text="Tipo de Combustible:", font=(self.font_family, 12)).pack(anchor="w")
                combustible_combo = ttk.Combobox(specific_frame, textvariable=combustible_var,
                                               values=["Gasolina", "Diesel", "Híbrido", "Eléctrico"])
                combustible_combo.pack(fill="x", pady=(5, 10))
                
            elif v_type == "motocicletas":
                ttk.Label(specific_frame, text="Cilindrada (cc):", font=(self.font_family, 12)).pack(anchor="w")
                ttk.Entry(specific_frame, textvariable=cilindrada_var).pack(fill="x", pady=(5, 10))
                
                ttk.Label(specific_frame, text="Tipo de Manubrio:", font=(self.font_family, 12)).pack(anchor="w")
                manubrio_combo = ttk.Combobox(specific_frame, textvariable=manubrio_var,
                                            values=["Deportivo", "Cruiser", "Touring", "Urbano"])
                manubrio_combo.pack(fill="x", pady=(5, 10))
                
            elif v_type == "camiones":
                ttk.Label(specific_frame, text="Capacidad de Carga (kg):", font=(self.font_family, 12)).pack(anchor="w")
                ttk.Entry(specific_frame, textvariable=carga_var).pack(fill="x", pady=(5, 10))
                
                ttk.Label(specific_frame, text="Número de Ejes:", font=(self.font_family, 12)).pack(anchor="w")
                ttk.Entry(specific_frame, textvariable=ejes_var).pack(fill="x", pady=(5, 10))

        type_combo.bind("<<ComboboxSelected>>", lambda e: update_specific_fields())
        update_specific_fields()

        # Disponibilidad
        disponible_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(main_frame, text="Disponible", variable=disponible_var).pack(pady=10)

        # Si es modo edición, cargar datos
        if mode == "edit" and vehicle_id:
            self.load_vehicle_data_for_edit(vehicle_id, vehicle_type_var.get(), {
                'id': id_var, 'marca': marca_var, 'modelo': modelo_var, 'año': año_var,
                'color': color_var, 'precio': precio_var, 'puertas': puertas_var,
                'combustible': combustible_var, 'cilindrada': cilindrada_var,
                'manubrio': manubrio_var, 'carga': carga_var, 'ejes': ejes_var,
                'disponible': disponible_var
            })
            id_entry.config(state="readonly")

        # Botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill="x", pady=(20, 0))

        btn_save = ttk.Button(buttons_frame, text="Guardar", style="Button.TButton",
                             command=lambda: self.save_vehicle(form_window, mode, vehicle_type_var.get(), {
                                 'id': id_var.get(), 'marca': marca_var.get(), 'modelo': modelo_var.get(),
                                 'año': año_var.get(), 'color': color_var.get(), 'precio': precio_var.get(),
                                 'puertas': puertas_var.get(), 'combustible': combustible_var.get(),
                                 'cilindrada': cilindrada_var.get(), 'manubrio': manubrio_var.get(),
                                 'carga': carga_var.get(), 'ejes': ejes_var.get(),
                                 'disponible': disponible_var.get()
                             }))
        btn_save.pack(side="left", padx=(0, 10))

        btn_cancel = ttk.Button(buttons_frame, text="Cancelar", style="Button.TButton",
                               command=form_window.destroy)
        btn_cancel.pack(side="left")

    def load_vehicle_data_for_edit(self, vehicle_id, vehicle_type, variables):
        """Cargar datos del vehículo para edición"""
        try:
            df = pd.read_csv(self.csv_files[vehicle_type])
            vehicle = df[df['ID'] == vehicle_id].iloc[0]
            
            variables['id'].set(str(vehicle['ID']))
            variables['marca'].set(vehicle['Marca'])
            variables['modelo'].set(vehicle['Modelo'])
            variables['año'].set(str(vehicle['Año']))
            variables['color'].set(vehicle['Color'])
            variables['precio'].set(str(vehicle['Precio']))
            variables['disponible'].set(bool(vehicle['Disponible']))
            
            if vehicle_type == "automoviles":
                variables['puertas'].set(str(vehicle['Puertas']))
                variables['combustible'].set(vehicle['Combustible'])
            elif vehicle_type == "motocicletas":
                variables['cilindrada'].set(str(vehicle['Cilindrada']))
                variables['manubrio'].set(vehicle['Manubrio'])
            elif vehicle_type == "camiones":
                variables['carga'].set(str(vehicle['Carga_kg']))
                variables['ejes'].set(str(vehicle['Ejes']))
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar datos del vehículo: {e}")

    def save_vehicle(self, window, mode, vehicle_type, data):
        """Guardar vehículo (agregar o editar)"""
        try:
            # Validar datos básicos
            if not all([data['id'], data['marca'], data['modelo'], data['año'], data['color'], data['precio']]):
                messagebox.showerror("Error", "Todos los campos básicos son obligatorios.")
                return
            
            # Validar tipos de datos
            vehicle_id = int(data['id'])
            año = int(data['año'])
            precio = float(data['precio'])
            
            # Crear diccionario de datos del vehículo
            vehicle_data = {
                'ID': vehicle_id,
                'Marca': data['marca'],
                'Modelo': data['modelo'],
                'Año': año,
                'Color': data['color'],
                'Precio': precio,
                'Disponible': data['disponible']
            }
            
            # Agregar campos específicos
            if vehicle_type == "automoviles":
                if not all([data['puertas'], data['combustible']]):
                    messagebox.showerror("Error", "Complete todos los campos específicos de automóviles.")
                    return
                vehicle_data['Puertas'] = int(data['puertas'])
                vehicle_data['Combustible'] = data['combustible']
                
            elif vehicle_type == "motocicletas":
                if not all([data['cilindrada'], data['manubrio']]):
                    messagebox.showerror("Error", "Complete todos los campos específicos de motocicletas.")
                    return
                vehicle_data['Cilindrada'] = int(data['cilindrada'])
                vehicle_data['Manubrio'] = data['manubrio']
                
            elif vehicle_type == "camiones":
                if not all([data['carga'], data['ejes']]):
                    messagebox.showerror("Error", "Complete todos los campos específicos de camiones.")
                    return
                vehicle_data['Carga_kg'] = float(data['carga'])
                vehicle_data['Ejes'] = int(data['ejes'])
            
            # Cargar CSV y verificar ID
            df = pd.read_csv(self.csv_files[vehicle_type])
            
            if mode == "add":
                if vehicle_id in df['ID'].values:
                    messagebox.showerror("Error", "Ya existe un vehículo con ese ID.")
                    return
                df = pd.concat([df, pd.DataFrame([vehicle_data])], ignore_index=True)
            else:  # edit
                df.loc[df['ID'] == vehicle_id, list(vehicle_data.keys())] = list(vehicle_data.values())
            
            # Guardar CSV
            df.to_csv(self.csv_files[vehicle_type], index=False)
            
            action = "agregado" if mode == "add" else "actualizado"
            messagebox.showinfo("Éxito", f"Vehículo {action} correctamente.")
            
            window.destroy()
            self.load_vehicles_table()
            
        except ValueError as e:
            messagebox.showerror("Error", "Verifique que los datos numéricos sean válidos.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar vehículo: {e}")

    # ==================== ADMINISTRACIÓN DE CLIENTES ====================
    
    def show_admin_clients(self):
        """Mostrar administración de clientes"""
        self.app.clear_content()
        
        # Contenedor principal
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.app.show_admin_menu)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text="👥 Administración de Clientes", 
                             font=(self.font_family, 24, "bold"), foreground=self.text_color)
        title_lbl.pack(side="left", padx=(20, 0))

        # Panel de botones de acción
        actions_frame = ttk.Frame(main_container, style="TFrame")
        actions_frame.pack(fill="x", pady=(0, 20))

        btn_add_client = ttk.Button(actions_frame, text="➕ Agregar Cliente", style="Button.TButton",
                                    command=self.show_add_client_form)
        btn_add_client.pack(side="left", padx=(0, 10))

        btn_refresh = ttk.Button(actions_frame, text="🔄 Refrescar", style="Button.TButton",
                                command=lambda: self.show_admin_clients())
        btn_refresh.pack(side="left", padx=(0, 10))

        # Tabla de clientes
        self.create_clients_table(main_container)
        self.load_clients_table()

    def create_clients_table(self, parent):
        """Crear tabla de clientes con scrollbar"""
        # Frame para la tabla
        table_frame = ttk.Frame(parent, style="TFrame")
        table_frame.pack(fill="both", expand=True)

        # Crear Treeview
        columns = ("ID", "Nombre", "Apellido", "Balance")
        self.clients_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)

        # Configurar columnas
        self.clients_tree.heading("ID", text="ID")
        self.clients_tree.heading("Nombre", text="Nombre")
        self.clients_tree.heading("Apellido", text="Apellido")
        self.clients_tree.heading("Balance", text="Balance")

        # Configurar ancho de columnas
        self.clients_tree.column("ID", width=80)
        self.clients_tree.column("Nombre", width=150)
        self.clients_tree.column("Apellido", width=150)
        self.clients_tree.column("Balance", width=120)

        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.clients_tree.yview)
        self.clients_tree.configure(yscrollcommand=scrollbar.set)

        # Pack table y scrollbar
        self.clients_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bind double-click para editar
        self.clients_tree.bind("<Double-1>", self.edit_client)

        # Menú contextual
        self.create_clients_context_menu()

    def create_clients_context_menu(self):
        """Crear menú contextual para la tabla de clientes"""
        self.clients_context_menu = tk.Menu(self.app, tearoff=0)
        self.clients_context_menu.add_command(label="✏️ Editar", command=self.edit_selected_client)
        self.clients_context_menu.add_command(label="🗑️ Eliminar", command=self.delete_selected_client)
        self.clients_context_menu.add_separator()
        self.clients_context_menu.add_command(label="👁️ Ver Detalles", command=self.view_client_details)
        self.clients_context_menu.add_command(label="📜 Ver Historial de Compras", command=self.view_client_purchase_history)

        self.clients_tree.bind("<Button-3>", self.show_clients_context_menu)

    def show_clients_context_menu(self, event):
        """Mostrar menú contextual de clientes"""
        try:
            self.clients_context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.clients_context_menu.grab_release()

    def load_clients_table(self):
        """Cargar datos de clientes en la tabla"""
        # Limpiar tabla
        for item in self.clients_tree.get_children():
            self.clients_tree.delete(item)
        
        try:
            df = pd.read_csv(self.csv_files['clientes_auth'])
            
            for _, client in df.iterrows():
                self.clients_tree.insert("", "end", values=(
                    client['ID'],
                    client['Nombre'],
                    client['Apellido'],
                    f"${client['Balance']:,.2f}"
                ))
                
        except FileNotFoundError:
            messagebox.showerror("Error", "No se encontró el archivo de clientes.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar clientes: {e}")

    def show_add_client_form(self):
        """Mostrar formulario para agregar cliente"""
        self.show_client_form(mode="add")

    def edit_client(self, event):
        """Editar cliente seleccionado (doble click)"""
        self.edit_selected_client()

    def edit_selected_client(self):
        """Editar cliente seleccionado"""
        selection = self.clients_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un cliente para editar.")
            return
        
        client_id = self.clients_tree.item(selection[0])['values'][0]
        self.show_client_form(mode="edit", client_id=client_id)

    def delete_selected_client(self):
        """Eliminar cliente seleccionado"""
        selection = self.clients_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un cliente para eliminar.")
            return
        
        client_values = self.clients_tree.item(selection[0])['values']
        client_id = client_values[0]
        client_info = f"{client_values[1]} {client_values[2]}"
        
        # Verificar si el cliente tiene transacciones
        try:
            df_trans = pd.read_csv(self.csv_files['transacciones'])
            if client_id in df_trans['ID_Cliente'].values:
                messagebox.showerror("Error", 
                                   f"No se puede eliminar el cliente {client_info} porque tiene transacciones registradas.")
                return
        except:
            pass
        
        result = messagebox.askyesno("Confirmar Eliminación", 
                                   f"¿Está seguro de que desea eliminar al cliente?\n\n{client_info}")
        
        if result:
            try:
                df = pd.read_csv(self.csv_files['clientes_auth'])
                df = df[df['ID'] != client_id]
                df.to_csv(self.csv_files['clientes_auth'], index=False)
                
                messagebox.showinfo("Éxito", "Cliente eliminado correctamente.")
                self.load_clients_table()
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al eliminar cliente: {e}")

    def view_client_details(self):
        """Ver detalles del cliente seleccionado"""
        selection = self.clients_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un cliente para ver detalles.")
            return
        
        client_values = self.clients_tree.item(selection[0])['values']
        details = f"""
Detalles del Cliente:
===================
ID: {client_values[0]}
Nombre: {client_values[1]}
Apellido: {client_values[2]}
Balance: {client_values[3]}
        """
        
        messagebox.showinfo("Detalles del Cliente", details)

    def view_client_purchase_history(self):
        """Ver historial de compras del cliente seleccionado"""
        selection = self.clients_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un cliente para ver su historial.")
            return
        
        client_id = self.clients_tree.item(selection[0])['values'][0]
        
        try:
            df_trans = pd.read_csv(self.csv_files['transacciones'])
            client_trans = df_trans[df_trans['ID_Cliente'] == client_id]
            
            if client_trans.empty:
                messagebox.showinfo("Historial de Compras", "El cliente no tiene compras registradas.")
                return
            
            # Crear ventana de historial
            history_window = tk.Toplevel(self.app)
            history_window.title("Historial de Compras del Cliente")
            history_window.geometry("700x400")
            history_window.configure(bg=self.bg_color)
            history_window.transient(self.app)
            
            # Frame principal
            main_frame = ttk.Frame(history_window, padding=20)
            main_frame.pack(fill="both", expand=True)
            
            # Título
            client_name = f"{self.clients_tree.item(selection[0])['values'][1]} {self.clients_tree.item(selection[0])['values'][2]}"
            ttk.Label(main_frame, text=f"Historial de Compras - {client_name}", 
                     font=(self.font_family, 16, "bold")).pack(pady=(0, 20))
            
            # Tabla de historial
            columns = ("ID", "Fecha", "Vehículo", "Monto")
            history_tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=12)
            
            for col in columns:
                history_tree.heading(col, text=col)
                if col == "Monto":
                    history_tree.column(col, width=100)
                else:
                    history_tree.column(col, width=150)
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=history_tree.yview)
            history_tree.configure(yscrollcommand=scrollbar.set)
            
            history_tree.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # Cargar datos
            total = 0
            for _, trans in client_trans.iterrows():
                vehicle_info = f"ID {trans['ID_Vehiculo']} ({trans['Tipo_Vehiculo']})"
                history_tree.insert("", "end", values=(
                    trans['ID_Transaccion'],
                    trans['Fecha'][:10],
                    vehicle_info,
                    f"${trans['Monto']:,.2f}"
                ))
                total += trans['Monto']
            
            # Total
            ttk.Label(main_frame, text=f"Total gastado: ${total:,.2f}", 
                     font=(self.font_family, 14, "bold"), 
                     foreground=self.accent_color).pack(pady=(10, 0))
            
            # Botón cerrar
            ttk.Button(main_frame, text="Cerrar", style="Button.TButton",
                      command=history_window.destroy).pack(pady=(20, 0))
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar historial: {e}")

    def show_client_form(self, mode="add", client_id=None):
        """Mostrar formulario de cliente (agregar/editar)"""
        form_window = tk.Toplevel(self.app)
        title = "Agregar Cliente" if mode == "add" else "Editar Cliente"
        form_window.title(title)
        form_window.geometry("400x450")
        form_window.configure(bg=self.bg_color)
        form_window.transient(self.app)
        form_window.grab_set()

        # Centrar ventana
        form_window.geometry("+{}+{}".format(
            int(self.app.winfo_x() + self.app.winfo_width()/2 - 200),
            int(self.app.winfo_y() + self.app.winfo_height()/2 - 225)
        ))

        # Frame principal
        main_frame = ttk.Frame(form_window, padding=20)
        main_frame.pack(fill="both", expand=True)

        # Título
        ttk.Label(main_frame, text=title, font=(self.font_family, 16, "bold")).pack(pady=(0, 20))

        # Campos del formulario
        ttk.Label(main_frame, text="ID:", font=(self.font_family, 12)).pack(anchor="w")
        id_var = tk.StringVar()
        id_entry = ttk.Entry(main_frame, textvariable=id_var)
        id_entry.pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Nombre:", font=(self.font_family, 12)).pack(anchor="w")
        nombre_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=nombre_var).pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Apellido:", font=(self.font_family, 12)).pack(anchor="w")
        apellido_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=apellido_var).pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Contraseña:", font=(self.font_family, 12)).pack(anchor="w")
        password_var = tk.StringVar()
        password_entry = ttk.Entry(main_frame, textvariable=password_var, show="*")
        password_entry.pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Balance inicial:", font=(self.font_family, 12)).pack(anchor="w")
        balance_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=balance_var).pack(fill="x", pady=(5, 15))

        # Si es modo edición, cargar datos
        if mode == "edit" and client_id:
            self.load_client_data_for_edit(client_id, {
                'id': id_var, 'nombre': nombre_var, 'apellido': apellido_var,
                'password': password_var, 'balance': balance_var
            })
            id_entry.config(state="readonly")
            # En modo edición, no mostrar la contraseña actual
            password_entry.delete(0, tk.END)
            ttk.Label(main_frame, text="(Dejar en blanco para mantener contraseña actual)", 
                     font=(self.font_family, 10), foreground=self.gray_text).pack()

        # Botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill="x", pady=(20, 0))

        btn_save = ttk.Button(buttons_frame, text="Guardar", style="Button.TButton",
                             command=lambda: self.save_client(form_window, mode, {
                                 'id': id_var.get(), 'nombre': nombre_var.get(), 
                                 'apellido': apellido_var.get(), 'password': password_var.get(),
                                 'balance': balance_var.get()
                             }))
        btn_save.pack(side="left", padx=(0, 10))

        btn_cancel = ttk.Button(buttons_frame, text="Cancelar", style="Button.TButton",
                               command=form_window.destroy)
        btn_cancel.pack(side="left")

    def load_client_data_for_edit(self, client_id, variables):
        """Cargar datos del cliente para edición"""
        try:
            df = pd.read_csv(self.csv_files['clientes_auth'])
            client = df[df['ID'] == client_id].iloc[0]
            
            variables['id'].set(str(client['ID']))
            variables['nombre'].set(client['Nombre'])
            variables['apellido'].set(client['Apellido'])
            variables['balance'].set(str(client['Balance']))
            # No cargar la contraseña por seguridad
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar datos del cliente: {e}")

    def save_client(self, window, mode, data):
        """Guardar cliente (agregar o editar)"""
        try:
            # Validar datos
            if not all([data['id'], data['nombre'], data['apellido']]):
                messagebox.showerror("Error", "ID, nombre y apellido son obligatorios.")
                return
            
            if mode == "add" and not data['password']:
                messagebox.showerror("Error", "La contraseña es obligatoria para nuevos clientes.")
                return
            
            # Validar tipos de datos
            client_id = int(data['id'])
            balance = float(data['balance']) if data['balance'] else 0.0
            
            # Cargar CSV
            df = pd.read_csv(self.csv_files['clientes_auth'])
            
            if mode == "add":
                if client_id in df['ID'].values:
                    messagebox.showerror("Error", "Ya existe un cliente con ese ID.")
                    return
                
                # Crear nuevo cliente
                new_client = {
                    'ID': client_id,
                    'Nombre': data['nombre'],
                    'Apellido': data['apellido'],
                    'Clave': self.hash_password(data['password']),
                    'Balance': balance
                }
                df = pd.concat([df, pd.DataFrame([new_client])], ignore_index=True)
                
            else:  # edit
                # Actualizar cliente existente
                index = df[df['ID'] == client_id].index[0]
                df.loc[index, 'Nombre'] = data['nombre']
                df.loc[index, 'Apellido'] = data['apellido']
                df.loc[index, 'Balance'] = balance
                
                # Solo actualizar contraseña si se proporcionó una nueva
                if data['password']:
                    df.loc[index, 'Clave'] = self.hash_password(data['password'])
            
            # Guardar CSV
            df.to_csv(self.csv_files['clientes_auth'], index=False)
            
            action = "agregado" if mode == "add" else "actualizado"
            messagebox.showinfo("Éxito", f"Cliente {action} correctamente.")
            
            window.destroy()
            self.load_clients_table()
            
        except ValueError as e:
            messagebox.showerror("Error", "Verifique que ID sea un número entero y el balance sea un número válido.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar cliente: {e}")

    # ==================== ADMINISTRACIÓN DE EMPLEADOS ====================
    
    def show_admin_employees(self):
        """Mostrar administración de empleados"""
        self.app.clear_content()
        
        # Contenedor principal
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.app.show_admin_menu)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text="👨‍💼 Administración de Empleados", 
                             font=(self.font_family, 24, "bold"), foreground=self.text_color)
        title_lbl.pack(side="left", padx=(20, 0))

        # Panel de botones de acción
        actions_frame = ttk.Frame(main_container, style="TFrame")
        actions_frame.pack(fill="x", pady=(0, 20))

        btn_add_employee = ttk.Button(actions_frame, text="➕ Agregar Empleado", style="Button.TButton",
                                      command=self.show_add_employee_form)
        btn_add_employee.pack(side="left", padx=(0, 10))

        btn_refresh = ttk.Button(actions_frame, text="🔄 Refrescar", style="Button.TButton",
                                command=lambda: self.show_admin_employees())
        btn_refresh.pack(side="left", padx=(0, 10))

        # Tabla de empleados
        self.create_employees_table(main_container)
        self.load_employees_table()

    def create_employees_table(self, parent):
        """Crear tabla de empleados con scrollbar"""
        # Frame para la tabla
        table_frame = ttk.Frame(parent, style="TFrame")
        table_frame.pack(fill="both", expand=True)

        # Crear Treeview
        columns = ("ID", "Nombre", "Apellido", "Puesto", "Salario", "Ventas", "Comisiones")
        self.employees_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)

        # Configurar columnas
        for col in columns:
            self.employees_tree.heading(col, text=col)
            if col in ["Salario", "Comisiones"]:
                self.employees_tree.column(col, width=100, anchor="e")
            elif col == "Ventas":
                self.employees_tree.column(col, width=80, anchor="center")
            else:
                self.employees_tree.column(col, width=120)

        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.employees_tree.yview)
        self.employees_tree.configure(yscrollcommand=scrollbar.set)

        # Pack table y scrollbar
        self.employees_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bind double-click para editar
        self.employees_tree.bind("<Double-1>", self.edit_employee)

        # Menú contextual
        self.create_employees_context_menu()

    def create_employees_context_menu(self):
        """Crear menú contextual para la tabla de empleados"""
        self.employees_context_menu = tk.Menu(self.app, tearoff=0)
        self.employees_context_menu.add_command(label="✏️ Editar", command=self.edit_selected_employee)
        self.employees_context_menu.add_command(label="🗑️ Eliminar", command=self.delete_selected_employee)
        self.employees_context_menu.add_separator()
        self.employees_context_menu.add_command(label="👁️ Ver Detalles", command=self.view_employee_details)
        self.employees_context_menu.add_command(label="📊 Ver Rendimiento", command=self.view_employee_performance)

        self.employees_tree.bind("<Button-3>", self.show_employees_context_menu)

    def show_employees_context_menu(self, event):
        """Mostrar menú contextual de empleados"""
        try:
            self.employees_context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.employees_context_menu.grab_release()

    def load_employees_table(self):
        """Cargar datos de empleados en la tabla"""
        # Limpiar tabla
        for item in self.employees_tree.get_children():
            self.employees_tree.delete(item)
        
        try:
            df_employees = pd.read_csv(self.csv_files['empleados_auth'])
            df_trans = pd.read_csv(self.csv_files['transacciones'])
            
            for _, employee in df_employees.iterrows():
                # Calcular ventas y comisiones
                emp_trans = df_trans[df_trans['ID_Empleado'] == employee['ID']]
                num_ventas = len(emp_trans)
                total_comisiones = emp_trans['Comision_Empleado'].sum() if not emp_trans.empty else 0
                
                self.employees_tree.insert("", "end", values=(
                    employee['ID'],
                    employee['Nombre'],
                    employee['Apellido'],
                    employee['Puesto'],
                    f"${employee['Salario']:,.2f}",
                    num_ventas,
                    f"${total_comisiones:,.2f}"
                ))
                
        except FileNotFoundError:
            messagebox.showerror("Error", "No se encontró el archivo de empleados.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar empleados: {e}")

    def show_add_employee_form(self):
        """Mostrar formulario para agregar empleado"""
        self.show_employee_form(mode="add")

    def edit_employee(self, event):
        """Editar empleado seleccionado (doble click)"""
        self.edit_selected_employee()

    def edit_selected_employee(self):
        """Editar empleado seleccionado"""
        selection = self.employees_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un empleado para editar.")
            return
        
        employee_id = self.employees_tree.item(selection[0])['values'][0]
        self.show_employee_form(mode="edit", employee_id=employee_id)

    def delete_selected_employee(self):
        """Eliminar empleado seleccionado"""
        selection = self.employees_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un empleado para eliminar.")
            return
        
        employee_values = self.employees_tree.item(selection[0])['values']
        employee_id = employee_values[0]
        employee_info = f"{employee_values[1]} {employee_values[2]}"
        
        # Verificar si el empleado tiene ventas
        try:
            df_trans = pd.read_csv(self.csv_files['transacciones'])
            if employee_id in df_trans['ID_Empleado'].values:
                messagebox.showerror("Error", 
                                   f"No se puede eliminar el empleado {employee_info} porque tiene ventas registradas.")
                return
        except:
            pass
        
        result = messagebox.askyesno("Confirmar Eliminación", 
                                   f"¿Está seguro de que desea eliminar al empleado?\n\n{employee_info}")
        
        if result:
            try:
                df = pd.read_csv(self.csv_files['empleados_auth'])
                df = df[df['ID'] != employee_id]
                df.to_csv(self.csv_files['empleados_auth'], index=False)
                
                messagebox.showinfo("Éxito", "Empleado eliminado correctamente.")
                self.load_employees_table()
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al eliminar empleado: {e}")

    def view_employee_details(self):
        """Ver detalles del empleado seleccionado"""
        selection = self.employees_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un empleado para ver detalles.")
            return
        
        employee_values = self.employees_tree.item(selection[0])['values']
        details = f"""
Detalles del Empleado:
===================
ID: {employee_values[0]}
Nombre: {employee_values[1]}
Apellido: {employee_values[2]}
Puesto: {employee_values[3]}
Salario: {employee_values[4]}
Total Ventas: {employee_values[5]}
Comisiones Totales: {employee_values[6]}
        """
        
        messagebox.showinfo("Detalles del Empleado", details)

    def view_employee_performance(self):
        """Ver rendimiento del empleado seleccionado"""
        selection = self.employees_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un empleado para ver su rendimiento.")
            return
        
        employee_id = self.employees_tree.item(selection[0])['values'][0]
        
        try:
            df_trans = pd.read_csv(self.csv_files['transacciones'])
            emp_trans = df_trans[df_trans['ID_Empleado'] == employee_id]
            
            if emp_trans.empty:
                messagebox.showinfo("Rendimiento del Empleado", "El empleado no tiene ventas registradas.")
                return
            
            # Crear ventana de rendimiento
            perf_window = tk.Toplevel(self.app)
            perf_window.title("Rendimiento del Empleado")
            perf_window.geometry("600x500")
            perf_window.configure(bg=self.bg_color)
            perf_window.transient(self.app)
            
            # Frame principal
            main_frame = ttk.Frame(perf_window, padding=20)
            main_frame.pack(fill="both", expand=True)
            
            # Título
            emp_name = f"{self.employees_tree.item(selection[0])['values'][1]} {self.employees_tree.item(selection[0])['values'][2]}"
            ttk.Label(main_frame, text=f"Rendimiento - {emp_name}", 
                     font=(self.font_family, 16, "bold")).pack(pady=(0, 20))
            
            # Métricas
            metrics_frame = ttk.Frame(main_frame, padding=15, relief="raised", borderwidth=2)
            metrics_frame.pack(fill="x", pady=(0, 20))
            
            total_ventas = len(emp_trans)
            monto_total = emp_trans['Monto'].sum()
            comision_total = emp_trans['Comision_Empleado'].sum()
            venta_promedio = emp_trans['Monto'].mean()
            
            metrics_text = f"""
📊 Total de ventas: {total_ventas}
💰 Monto total vendido: ${monto_total:,.2f}
💼 Comisiones totales: ${comision_total:,.2f}
📈 Venta promedio: ${venta_promedio:,.2f}
"""
            
            ttk.Label(metrics_frame, text=metrics_text, 
                     font=(self.font_family, 12), justify="left").pack()
            
            # Tabla de ventas recientes
            ttk.Label(main_frame, text="Últimas 10 ventas:", 
                     font=(self.font_family, 14, "bold")).pack(pady=(10, 5))
            
            # Tabla
            columns = ("ID", "Fecha", "Vehículo", "Monto", "Comisión")
            sales_tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=8)
            
            for col in columns:
                sales_tree.heading(col, text=col)
                if col in ["Monto", "Comisión"]:
                    sales_tree.column(col, width=80, anchor="e")
                else:
                    sales_tree.column(col, width=100)
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=sales_tree.yview)
            sales_tree.configure(yscrollcommand=scrollbar.set)
            
            sales_tree.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # Cargar últimas 10 ventas
            recent_sales = emp_trans.nlargest(10, 'ID_Transaccion')
            for _, sale in recent_sales.iterrows():
                sales_tree.insert("", "end", values=(
                    sale['ID_Transaccion'],
                    sale['Fecha'][:10],
                    f"{sale['Tipo_Vehiculo']} ID {sale['ID_Vehiculo']}",
                    f"${sale['Monto']:,.2f}",
                    f"${sale['Comision_Empleado']:,.2f}"
                ))
            
            # Botón cerrar
            ttk.Button(main_frame, text="Cerrar", style="Button.TButton",
                      command=perf_window.destroy).pack(pady=(20, 0))
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar rendimiento: {e}")

    def show_employee_form(self, mode="add", employee_id=None):
        """Mostrar formulario de empleado (agregar/editar)"""
        form_window = tk.Toplevel(self.app)
        title = "Agregar Empleado" if mode == "add" else "Editar Empleado"
        form_window.title(title)
        form_window.geometry("400x500")
        form_window.configure(bg=self.bg_color)
        form_window.transient(self.app)
        form_window.grab_set()

        # Centrar ventana
        form_window.geometry("+{}+{}".format(
            int(self.app.winfo_x() + self.app.winfo_width()/2 - 200),
            int(self.app.winfo_y() + self.app.winfo_height()/2 - 250)
        ))

        # Frame principal
        main_frame = ttk.Frame(form_window, padding=20)
        main_frame.pack(fill="both", expand=True)

        # Título
        ttk.Label(main_frame, text=title, font=(self.font_family, 16, "bold")).pack(pady=(0, 20))

        # Campos del formulario
        ttk.Label(main_frame, text="ID:", font=(self.font_family, 12)).pack(anchor="w")
        id_var = tk.StringVar()
        id_entry = ttk.Entry(main_frame, textvariable=id_var)
        id_entry.pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Nombre:", font=(self.font_family, 12)).pack(anchor="w")
        nombre_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=nombre_var).pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Apellido:", font=(self.font_family, 12)).pack(anchor="w")
        apellido_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=apellido_var).pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Contraseña:", font=(self.font_family, 12)).pack(anchor="w")
        password_var = tk.StringVar()
        password_entry = ttk.Entry(main_frame, textvariable=password_var, show="*")
        password_entry.pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Puesto:", font=(self.font_family, 12)).pack(anchor="w")
        puesto_var = tk.StringVar()
        puesto_combo = ttk.Combobox(main_frame, textvariable=puesto_var,
                                   values=["Vendedor", "Vendedor Senior", "Vendedora", 
                                          "Gerente de Ventas", "Asesora Comercial", "Mecánico"])
        puesto_combo.pack(fill="x", pady=(5, 10))

        ttk.Label(main_frame, text="Salario:", font=(self.font_family, 12)).pack(anchor="w")
        salario_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=salario_var).pack(fill="x", pady=(5, 15))

        # Si es modo edición, cargar datos
        if mode == "edit" and employee_id:
            self.load_employee_data_for_edit(employee_id, {
                'id': id_var, 'nombre': nombre_var, 'apellido': apellido_var,
                'password': password_var, 'puesto': puesto_var, 'salario': salario_var
            })
            id_entry.config(state="readonly")
            # En modo edición, no mostrar la contraseña actual
            password_entry.delete(0, tk.END)
            ttk.Label(main_frame, text="(Dejar en blanco para mantener contraseña actual)", 
                     font=(self.font_family, 10), foreground=self.gray_text).pack()

        # Botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill="x", pady=(20, 0))

        btn_save = ttk.Button(buttons_frame, text="Guardar", style="Button.TButton",
                             command=lambda: self.save_employee(form_window, mode, {
                                 'id': id_var.get(), 'nombre': nombre_var.get(), 
                                 'apellido': apellido_var.get(), 'password': password_var.get(),
                                 'puesto': puesto_var.get(), 'salario': salario_var.get()
                             }))
        btn_save.pack(side="left", padx=(0, 10))

        btn_cancel = ttk.Button(buttons_frame, text="Cancelar", style="Button.TButton",
                               command=form_window.destroy)
        btn_cancel.pack(side="left")

    def load_employee_data_for_edit(self, employee_id, variables):
        """Cargar datos del empleado para edición"""
        try:
            df = pd.read_csv(self.csv_files['empleados_auth'])
            employee = df[df['ID'] == employee_id].iloc[0]
            
            variables['id'].set(str(employee['ID']))
            variables['nombre'].set(employee['Nombre'])
            variables['apellido'].set(employee['Apellido'])
            variables['puesto'].set(employee['Puesto'])
            variables['salario'].set(str(employee['Salario']))
            # No cargar la contraseña por seguridad
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar datos del empleado: {e}")

    def save_employee(self, window, mode, data):
        """Guardar empleado (agregar o editar)"""
        try:
            # Validar datos
            if not all([data['id'], data['nombre'], data['apellido'], data['puesto'], data['salario']]):
                messagebox.showerror("Error", "Todos los campos son obligatorios excepto la contraseña en modo edición.")
                return
            
            if mode == "add" and not data['password']:
                messagebox.showerror("Error", "La contraseña es obligatoria para nuevos empleados.")
                return
            
            # Validar tipos de datos
            employee_id = int(data['id'])
            salario = float(data['salario'])
            
            # Cargar CSV
            df = pd.read_csv(self.csv_files['empleados_auth'])
            
            if mode == "add":
                if employee_id in df['ID'].values:
                    messagebox.showerror("Error", "Ya existe un empleado con ese ID.")
                    return
                
                # Crear nuevo empleado
                new_employee = {
                    'ID': employee_id,
                    'Nombre': data['nombre'],
                    'Apellido': data['apellido'],
                    'Clave': self.hash_password(data['password']),
                    'Puesto': data['puesto'],
                    'Salario': salario
                }
                df = pd.concat([df, pd.DataFrame([new_employee])], ignore_index=True)
                
            else:  # edit
                # Actualizar empleado existente
                index = df[df['ID'] == employee_id].index[0]
                df.loc[index, 'Nombre'] = data['nombre']
                df.loc[index, 'Apellido'] = data['apellido']
                df.loc[index, 'Puesto'] = data['puesto']
                df.loc[index, 'Salario'] = salario
                
                # Solo actualizar contraseña si se proporcionó una nueva
                if data['password']:
                    df.loc[index, 'Clave'] = self.hash_password(data['password'])
            
            # Guardar CSV
            df.to_csv(self.csv_files['empleados_auth'], index=False)
            
            action = "agregado" if mode == "add" else "actualizado"
            messagebox.showinfo("Éxito", f"Empleado {action} correctamente.")
            
            window.destroy()
            self.load_employees_table()
            
        except ValueError as e:
            messagebox.showerror("Error", "Verifique que ID sea un número entero y el salario sea un número válido.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar empleado: {e}")

    # ==================== DASHBOARD FINANCIERO ====================
    
    def show_admin_dashboard(self):
        """Mostrar dashboard financiero del administrador"""
        if not MATPLOTLIB_AVAILABLE:
            messagebox.showerror("Error", 
                               "Matplotlib no está disponible para mostrar gráficos.\n\n"
                               "Para instalar matplotlib, ejecute:\n"
                               "pip install matplotlib\n\n"
                               "El dashboard funcionará sin gráficos por ahora.")
            # Mostrar dashboard sin gráficos
            self._show_dashboard_without_charts()
            return
            
        self.app.clear_content()
        
        # Contenedor principal
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.app.show_admin_menu)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text="📊 Dashboard Financiero", 
                             font=(self.font_family, 24, "bold"), foreground=self.text_color)
        title_lbl.pack(side="left", padx=(20, 0))

        # Crear notebook para pestañas
        notebook = ttk.Notebook(main_container)
        notebook.pack(fill="both", expand=True)

        # Pestaña de resumen
        self.create_summary_tab(notebook)
        
        # Pestaña de gráficos
        self.create_charts_tab(notebook)
        
        # Pestaña de transacciones
        self.create_transactions_tab(notebook)

    def _show_dashboard_without_charts(self):
        """Mostrar dashboard simplificado sin gráficos"""
        self.app.clear_content()
        
        # Contenedor principal
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Header con botón volver
        header_frame = ttk.Frame(main_container, style="TFrame")
        header_frame.pack(fill="x", pady=(0, 20))

        btn_back = ttk.Button(header_frame, text="← Volver", style="Button.TButton",
                             command=self.app.show_admin_menu)
        btn_back.pack(side="left")

        title_lbl = ttk.Label(header_frame, text="📊 Dashboard Financiero (Modo Texto)", 
                             font=(self.font_family, 24, "bold"), foreground=self.text_color)
        title_lbl.pack(side="left", padx=(20, 0))

        # Crear notebook simplificado
        notebook = ttk.Notebook(main_container)
        notebook.pack(fill="both", expand=True)

        # Solo pestaña de resumen y transacciones (sin gráficos)
        self.create_summary_tab(notebook)
        self.create_transactions_tab(notebook)

    def create_summary_tab(self, notebook):
        """Crear pestaña de resumen financiero"""
        summary_frame = ttk.Frame(notebook)
        notebook.add(summary_frame, text="💰 Resumen Financiero")
        
        # Calcular métricas
        metrics = self.calculate_financial_metrics()
        
        # Grid de métricas
        metrics_container = ttk.Frame(summary_frame, padding=20)
        metrics_container.pack(fill="x")
        
        # Configurar grid
        for i in range(4):
            metrics_container.columnconfigure(i, weight=1)
        
        # Tarjetas de métricas
        self.create_metric_card(metrics_container, "💵 Ingresos Totales", 
                               f"${metrics['ingresos_totales']:,.2f}", 0, 0, self.accent_color)
        
        self.create_metric_card(metrics_container, "🛒 Total Ventas", 
                               f"{metrics['total_ventas']}", 0, 1, "#28a745")
        
        self.create_metric_card(metrics_container, "💼 Comisiones", 
                               f"${metrics['comisiones_totales']:,.2f}", 0, 2, "#fd7e14")
        
        self.create_metric_card(metrics_container, "💰 Ganancia Neta", 
                               f"${metrics['ganancia_neta']:,.2f}", 0, 3, "#6f42c1")
        
        # Información adicional
        info_frame = ttk.LabelFrame(summary_frame, text="Información Adicional", padding=20)
        info_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        info_text = f"""
📈 Venta Promedio: ${metrics['venta_promedio']:,.2f}
📅 Período: Último mes
🎯 Mejor Empleado: {metrics['mejor_empleado']}
🚗 Tipo de vehículo más vendido: {metrics['tipo_mas_vendido']}
        """
        
        ttk.Label(info_frame, text=info_text, font=(self.font_family, 12), 
                 justify="left").pack(anchor="w")

    def create_metric_card(self, parent, title, value, row, col, color):
        """Crear tarjeta de métrica"""
        card = ttk.Frame(parent, padding=15, relief="raised", borderwidth=2)
        card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        ttk.Label(card, text=title, font=(self.font_family, 12, "bold"), 
                 foreground=self.gray_text).pack()
        ttk.Label(card, text=value, font=(self.font_family, 18, "bold"), 
                 foreground=color).pack(pady=(5, 0))

    def calculate_financial_metrics(self):
        """Calcular métricas financieras"""
        try:
            df_transacciones = pd.read_csv(self.csv_files['transacciones'])
            
            if df_transacciones.empty:
                return {
                    'ingresos_totales': 0,
                    'total_ventas': 0,
                    'comisiones_totales': 0,
                    'ganancia_neta': 0,
                    'venta_promedio': 0,
                    'mejor_empleado': 'N/A',
                    'tipo_mas_vendido': 'N/A'
                }
            
            ingresos_totales = df_transacciones['Monto'].sum()
            total_ventas = len(df_transacciones)
            comisiones_totales = df_transacciones['Comision_Empleado'].sum()
            ganancia_neta = ingresos_totales - comisiones_totales
            venta_promedio = df_transacciones['Monto'].mean()
            
            # Mejor empleado (por monto de ventas)
            ventas_por_empleado = df_transacciones[df_transacciones['ID_Empleado'] != ''].groupby('ID_Empleado')['Monto'].sum()
            mejor_empleado_id = ventas_por_empleado.idxmax() if not ventas_por_empleado.empty else 'N/A'
            
            # Obtener nombre del mejor empleado
            mejor_empleado = 'N/A'
            if mejor_empleado_id != 'N/A':
                try:
                    df_empleados = pd.read_csv(self.csv_files['empleados_auth'])
                    empleado = df_empleados[df_empleados['ID'] == mejor_empleado_id].iloc[0]
                    mejor_empleado = f"{empleado['Nombre']} {empleado['Apellido']}"
                except:
                    mejor_empleado = f"ID: {mejor_empleado_id}"
            
            # Tipo de vehículo más vendido
            tipo_mas_vendido = df_transacciones['Tipo_Vehiculo'].mode()
            tipo_mas_vendido = tipo_mas_vendido.iloc[0].title() if not tipo_mas_vendido.empty else 'N/A'
            
            return {
                'ingresos_totales': ingresos_totales,
                'total_ventas': total_ventas,
                'comisiones_totales': comisiones_totales,
                'ganancia_neta': ganancia_neta,
                'venta_promedio': venta_promedio,
                'mejor_empleado': mejor_empleado,
                'tipo_mas_vendido': tipo_mas_vendido
            }
            
        except FileNotFoundError:
            return {
                'ingresos_totales': 0,
                'total_ventas': 0,
                'comisiones_totales': 0,
                'ganancia_neta': 0,
                'venta_promedio': 0,
                'mejor_empleado': 'N/A',
                'tipo_mas_vendido': 'N/A'
            }

    def create_charts_tab(self, notebook):
        """Crear pestaña de gráficos"""
        charts_frame = ttk.Frame(notebook)
        notebook.add(charts_frame, text="📊 Gráficos")
        
        # Botones para diferentes tipos de gráficos
        buttons_frame = ttk.Frame(charts_frame, padding=10)
        buttons_frame.pack(fill="x")
        
        btn_pie = ttk.Button(buttons_frame, text="🥧 Gráfico de Torta", 
                            command=self.show_pie_chart)
        btn_pie.pack(side="left", padx=5)
        
        btn_bar = ttk.Button(buttons_frame, text="📊 Gráfico de Barras", 
                            command=self.show_bar_chart)
        btn_bar.pack(side="left", padx=5)
        
        btn_line = ttk.Button(buttons_frame, text="📈 Gráfico de Líneas", 
                             command=self.show_line_chart)
        btn_line.pack(side="left", padx=5)
        
        btn_scatter = ttk.Button(buttons_frame, text="🔴 Gráfico de Dispersión", 
                                command=self.show_scatter_chart)
        btn_scatter.pack(side="left", padx=5)
        
        # Frame para mostrar gráficos
        self.chart_frame = ttk.Frame(charts_frame)
        self.chart_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def create_transactions_tab(self, notebook):
        """Crear pestaña de transacciones"""
        trans_frame = ttk.Frame(notebook)
        notebook.add(trans_frame, text="💳 Transacciones")
        
        # Filtros
        filters_frame = ttk.Frame(trans_frame, padding=10)
        filters_frame.pack(fill="x")
        
        ttk.Label(filters_frame, text="Filtrar por fecha:").pack(side="left", padx=(0, 10))
        
        # ComboBox para período
        self.period_var = tk.StringVar(value="Último mes")
        period_combo = ttk.Combobox(filters_frame, textvariable=self.period_var,
                                   values=["Último mes", "Últimos 3 meses", "Último año", "Todo"],
                                   state="readonly")
        period_combo.pack(side="left", padx=5)
        period_combo.bind("<<ComboboxSelected>>", lambda e: self.load_transactions_table())
        
        btn_refresh = ttk.Button(filters_frame, text="🔄 Refrescar", 
                                command=self.load_transactions_table)
        btn_refresh.pack(side="left", padx=10)
        
        # Tabla de transacciones
        self.create_transactions_table(trans_frame)
        self.load_transactions_table()

    def create_transactions_table(self, parent):
        """Crear tabla de transacciones"""
        table_frame = ttk.Frame(parent)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        columns = ("ID", "Fecha", "Tipo", "Vehículo", "Cliente", "Empleado", "Monto")
        self.transactions_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Configurar columnas
        for col in columns:
            self.transactions_tree.heading(col, text=col)
            if col == "Monto":
                self.transactions_tree.column(col, width=100, anchor="e")
            elif col == "Fecha":
                self.transactions_tree.column(col, width=120)
            else:
                self.transactions_tree.column(col, width=80)
        
        # Scrollbar
        scrollbar_trans = ttk.Scrollbar(table_frame, orient="vertical", command=self.transactions_tree.yview)
        self.transactions_tree.configure(yscrollcommand=scrollbar_trans.set)
        
        self.transactions_tree.pack(side="left", fill="both", expand=True)
        scrollbar_trans.pack(side="right", fill="y")

    def load_transactions_table(self):
        """Cargar transacciones en la tabla"""
        # Limpiar tabla
        for item in self.transactions_tree.get_children():
            self.transactions_tree.delete(item)
        
        try:
            df_transacciones = pd.read_csv(self.csv_files['transacciones'])
            
            if df_transacciones.empty:
                return
            
            # Filtrar por período
            period = self.period_var.get()
            if period != "Todo":
                df_transacciones['Fecha'] = pd.to_datetime(df_transacciones['Fecha'])
                now = datetime.now()
                
                if period == "Último mes":
                    start_date = now - timedelta(days=30)
                elif period == "Últimos 3 meses":
                    start_date = now - timedelta(days=90)
                elif period == "Último año":
                    start_date = now - timedelta(days=365)
                
                df_transacciones = df_transacciones[df_transacciones['Fecha'] >= start_date]
            
            # Cargar datos en la tabla
            for _, trans in df_transacciones.iterrows():
                # Obtener información del vehículo
                vehicle_info = self.get_vehicle_info_for_transaction(trans['ID_Vehiculo'], trans['Tipo_Vehiculo'])
                
                # Obtener información del cliente
                client_info = self.get_client_info_for_transaction(trans['ID_Cliente'])
                
                # Obtener información del empleado
                employee_info = self.get_employee_info_for_transaction(trans['ID_Empleado'])
                
                self.transactions_tree.insert("", "end", values=(
                    trans['ID_Transaccion'],
                    trans['Fecha'][:10] if len(str(trans['Fecha'])) > 10 else trans['Fecha'],
                    trans['Tipo'].title(),
                    vehicle_info,
                    client_info,
                    employee_info,
                    f"${trans['Monto']:,.2f}"
                ))
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar transacciones: {e}")

    def get_vehicle_info_for_transaction(self, vehicle_id, vehicle_type):
        """Obtener información del vehículo para la transacción"""
        try:
            df = pd.read_csv(self.csv_files[vehicle_type])
            vehicle = df[df['ID'] == vehicle_id]
            if not vehicle.empty:
                row = vehicle.iloc[0]
                return f"{row['Marca']} {row['Modelo']}"
            return f"ID: {vehicle_id}"
        except:
            return f"ID: {vehicle_id}"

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

    def get_employee_info_for_transaction(self, employee_id):
        """Obtener información del empleado para la transacción"""
        if employee_id == '' or pd.isna(employee_id):
            return "Cliente directo"
        try:
            df = pd.read_csv(self.csv_files['empleados_auth'])
            employee = df[df['ID'] == employee_id]
            if not employee.empty:
                row = employee.iloc[0]
                return f"{row['Nombre']} {row['Apellido']}"
            return f"ID: {employee_id}"
        except:
            return f"ID: {employee_id}"

    def show_pie_chart(self):
        """Mostrar gráfico de torta"""
        if not MATPLOTLIB_AVAILABLE:
            messagebox.showerror("Error", "Matplotlib no está disponible. Instale matplotlib para ver gráficos:\npip install matplotlib")
            return
            
        self.clear_chart_frame()
        
        try:
            df_transacciones = pd.read_csv(self.csv_files['transacciones'])
            
            if df_transacciones.empty:
                ttk.Label(self.chart_frame, text="No hay datos para mostrar", 
                         font=(self.font_family, 14)).pack(pady=50)
                return
            
            # Datos para el gráfico de torta (ventas por tipo de vehículo)
            ventas_por_tipo = df_transacciones.groupby('Tipo_Vehiculo')['Monto'].sum()
            
            fig, ax = plt.subplots(figsize=(8, 6))
            ax.pie(ventas_por_tipo.values, labels=[tipo.title() for tipo in ventas_por_tipo.index], 
                   autopct='%1.1f%%', startangle=90)
            ax.set_title('Ventas por Tipo de Vehículo', fontsize=14, fontweight='bold')
            
            # Integrar con tkinter
            canvas = FigureCanvasTkAgg(fig, self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar gráfico: {e}")

    def show_line_chart(self):
        """Mostrar gráfico de líneas"""
        if not MATPLOTLIB_AVAILABLE:
            messagebox.showerror("Error", "Matplotlib no está disponible. Instale matplotlib para ver gráficos:\npip install matplotlib")
            return
            
        self.clear_chart_frame()
        
        try:
            df_transacciones = pd.read_csv(self.csv_files['transacciones'])
            
            if df_transacciones.empty:
                ttk.Label(self.chart_frame, text="No hay datos para mostrar", 
                         font=(self.font_family, 14)).pack(pady=50)
                return
            
            # Convertir fechas y agrupar por día
            df_transacciones['Fecha'] = pd.to_datetime(df_transacciones['Fecha'])
            df_transacciones['Fecha_dia'] = df_transacciones['Fecha'].dt.date
            ventas_por_dia = df_transacciones.groupby('Fecha_dia')['Monto'].sum()
            
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.plot(ventas_por_dia.index, ventas_por_dia.values, marker='o', linewidth=2, markersize=6)
            ax.set_xlabel('Fecha')
            ax.set_ylabel('Ventas ($)')
            ax.set_title('Evolución de Ventas en el Tiempo', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            
            # Formatear fechas en el eje x
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            canvas = FigureCanvasTkAgg(fig, self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar gráfico: {e}")

    def show_scatter_chart(self):
        """Mostrar gráfico de dispersión"""
        if not MATPLOTLIB_AVAILABLE:
            messagebox.showerror("Error", "Matplotlib no está disponible. Instale matplotlib para ver gráficos:\npip install matplotlib")
            return
            
        self.clear_chart_frame()
        
        try:
            # Cargar datos de vehículos para gráfico de dispersión (Precio vs Año)
            all_vehicles = []
            colors = []
            
            for vehicle_type, color in [('automoviles', 'blue'), ('motocicletas', 'red'), ('camiones', 'green')]:
                try:
                    df = pd.read_csv(self.csv_files[vehicle_type])
                    for _, vehicle in df.iterrows():
                        all_vehicles.append([vehicle['Año'], vehicle['Precio']])
                        colors.append(color)
                except:
                    continue
            
            if not all_vehicles:
                ttk.Label(self.chart_frame, text="No hay datos para mostrar", 
                         font=(self.font_family, 14)).pack(pady=50)
                return
            
            # Separar datos por eje
            years = [v[0] for v in all_vehicles]
            prices = [v[1] for v in all_vehicles]
            
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.scatter(years, prices, c=colors, alpha=0.6, s=50)
            ax.set_xlabel('Año')
            ax.set_ylabel('Precio ($)')
            ax.set_title('Relación Precio vs Año de Vehículos', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            
            # Leyenda
            ax.scatter([], [], c='blue', label='Automóviles')
            ax.scatter([], [], c='red', label='Motocicletas')
            ax.scatter([], [], c='green', label='Camiones')
            ax.legend()
            
            plt.tight_layout()
            
            canvas = FigureCanvasTkAgg(fig, self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar gráfico: {e}")

    def clear_chart_frame(self):
        """Limpiar el frame de gráficos"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

    def show_bar_chart(self):
        """Mostrar gráfico de barras"""
        if not MATPLOTLIB_AVAILABLE:
            messagebox.showerror("Error", "Matplotlib no está disponible. Instale matplotlib para ver gráficos:\npip install matplotlib")
            return
            
        self.clear_chart_frame()
        
        try:
            df_transacciones = pd.read_csv(self.csv_files['transacciones'])
            
            if df_transacciones.empty:
                ttk.Label(self.chart_frame, text="No hay datos para mostrar", 
                         font=(self.font_family, 14)).pack(pady=50)
                return
            
            # Datos para el gráfico de barras (ventas por empleado)
            ventas_empleados = df_transacciones[df_transacciones['ID_Empleado'] != ''].groupby('ID_Empleado')['Monto'].sum()
            
            fig, ax = plt.subplots(figsize=(10, 6))
            bars = ax.bar(range(len(ventas_empleados)), ventas_empleados.values)
            ax.set_xlabel('Empleados')
            ax.set_ylabel('Ventas ($)')
            ax.set_title('Ventas por Empleado', fontsize=14, fontweight='bold')
            ax.set_xticks(range(len(ventas_empleados)))
            ax.set_xticklabels([f"Emp {emp_id}" for emp_id in ventas_empleados.index])
            
            # Agregar valores en las barras
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'${height:,.0f}', ha='center', va='bottom')
            
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            canvas = FigureCanvasTkAgg(fig, self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar gráfico: {e}")