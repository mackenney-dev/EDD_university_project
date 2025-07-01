"""
Ventana del catálogo de vehículos
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, List
import os

from models.vehiculo import Vehiculo, Automovil, Motocicleta, Camion

class CatalogWindow:
    """Ventana del catálogo de vehículos"""
    
    def __init__(self, parent, data_manager, config, public_mode=False):
        """
        Inicializa la ventana del catálogo
        
        Args:
            parent: Widget padre
            data_manager: Gestor de datos
            config: Configuración de la aplicación
            public_mode: Si True, oculta botones de acción (solo vista)
        """
        self.parent = parent
        self.data_manager = data_manager
        self.config = config
        self.concesionaria = data_manager.get_concesionaria()
        self.vehiculos_mostrados = []
        self.public_mode = public_mode
        
        self.setup_ui()
        self.load_vehicles()
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame principal
        self.main_frame = tk.Frame(self.parent, bg=self.config.get_color("background"))
        self.main_frame.pack(expand=True, fill="both", padx=0, pady=0)
        self.main_frame.grid_propagate(False)
        
        # Header
        self.setup_header()
        
        # Filtros
        self.setup_filters()
        
        # Catálogo
        self.setup_catalog()
    
    def setup_header(self):
        """Configura el header de la ventana"""
        header_frame = tk.Frame(self.main_frame, bg=self.config.get_color("background"))
        header_frame.pack(fill="x", pady=(0, 20))
        
        # Título
        title_label = tk.Label(
            header_frame,
            text="Catálogo de Vehículos",
            font=self.config.get_font("title"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        title_label.pack(side="left")
        
        # Búsqueda rápida
        search_frame = tk.Frame(header_frame, bg=self.config.get_color("background"))
        search_frame.pack(side="right")
        
        tk.Label(
            search_frame,
            text="Buscar:",
            font=self.config.get_font("body"),
            fg=self.config.get_color("text"),
            bg=self.config.get_color("background")
        ).pack(side="left", padx=(0, 10))
        
        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=(0, 10))
        self.search_entry.bind('<KeyRelease>', self.on_search)
        
        # Botón de búsqueda
        search_button = tk.Button(
            search_frame,
            text="Buscar",
            font=self.config.get_font("small"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("secondary"),
            relief="flat",
            command=self.on_search
        )
        search_button.pack(side="left")
    
    def setup_filters(self):
        """Configura los filtros"""
        filters_frame = tk.LabelFrame(
            self.main_frame,
            text="Filtros",
            font=self.config.get_font("subtitle"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("background")
        )
        filters_frame.pack(fill="x", pady=(0, 20))
        
        # Configurar búsqueda hash primero
        self.setup_search_with_hash(filters_frame)
        
        # Filtros básicos
        basic_filters = tk.Frame(filters_frame, bg=self.config.get_color("background"))
        basic_filters.pack(fill="x", padx=10, pady=10)
        
        # Primera fila
        row1 = tk.Frame(basic_filters, bg=self.config.get_color("background"))
        row1.pack(fill="x", pady=(0, 10))
        
        # Marca
        tk.Label(row1, text="Marca:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.marca_var = tk.StringVar()
        self.marca_combo = ttk.Combobox(row1, textvariable=self.marca_var, width=15)
        self.marca_combo.pack(side="left", padx=(0, 20))
        
        # Modelo
        tk.Label(row1, text="Modelo:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.modelo_var = tk.StringVar()
        self.modelo_combo = ttk.Combobox(row1, textvariable=self.modelo_var, width=15)
        self.modelo_combo.pack(side="left", padx=(0, 20))
        
        # Año
        tk.Label(row1, text="Año:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.año_var = tk.StringVar()
        self.año_combo = ttk.Combobox(row1, textvariable=self.año_var, width=10)
        self.año_combo.pack(side="left", padx=(0, 20))
        
        # Segunda fila
        row2 = tk.Frame(basic_filters, bg=self.config.get_color("background"))
        row2.pack(fill="x", pady=(0, 10))
        
        # Color
        tk.Label(row2, text="Color:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.color_var = tk.StringVar()
        self.color_combo = ttk.Combobox(row2, textvariable=self.color_var, width=15)
        self.color_combo.pack(side="left", padx=(0, 20))
        
        # Tipo de vehículo
        tk.Label(row2, text="Tipo:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.tipo_var = tk.StringVar()
        self.tipo_combo = ttk.Combobox(row2, textvariable=self.tipo_var, width=15, 
                                      values=["", "automovil", "motocicleta", "camion"])
        self.tipo_combo.pack(side="left", padx=(0, 20))
        
        # Precio mínimo
        tk.Label(row2, text="Precio min:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.precio_min_var = tk.StringVar()
        self.precio_min_entry = ttk.Entry(row2, textvariable=self.precio_min_var, width=12)
        self.precio_min_entry.pack(side="left", padx=(0, 10))
        
        # Precio máximo
        tk.Label(row2, text="Precio max:", font=self.config.get_font("body"), 
                fg=self.config.get_color("text"), bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.precio_max_var = tk.StringVar()
        self.precio_max_entry = ttk.Entry(row2, textvariable=self.precio_max_var, width=12)
        self.precio_max_entry.pack(side="left")
        
        # Filtros específicos por tipo
        self.specific_filters_frame = tk.Frame(filters_frame, bg=self.config.get_color("background"))
        self.specific_filters_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        # Botones de filtros
        buttons_frame = tk.Frame(filters_frame, bg=self.config.get_color("background"))
        buttons_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        apply_button = tk.Button(
            buttons_frame,
            text="Aplicar Filtros",
            font=self.config.get_font("button"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("primary"),
            relief="flat",
            command=self.apply_filters
        )
        apply_button.pack(side="left", padx=(0, 10))
        
        clear_button = tk.Button(
            buttons_frame,
            text="Limpiar Filtros",
            font=self.config.get_font("button"),
            fg=self.config.get_color("text"),
            bg=self.config.get_color("gray"),
            relief="flat",
            command=self.clear_filters
        )
        clear_button.pack(side="left")
        
        # Bind eventos
        self.tipo_combo.bind('<<ComboboxSelected>>', self.on_tipo_change)
    
    def setup_catalog(self):
        """Configura el área del catálogo"""
        # Frame del catálogo
        catalog_frame = tk.Frame(self.main_frame, bg=self.config.get_color("background"))
        catalog_frame.pack(expand=True, fill="both")
        catalog_frame.grid_propagate(False)
        
        # Canvas y scrollbar
        self.canvas = tk.Canvas(catalog_frame, bg=self.config.get_color("background"), highlightthickness=0)
        scrollbar = ttk.Scrollbar(catalog_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=self.config.get_color("background"))
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def load_vehicles(self):
        """Carga los vehículos y actualiza los filtros"""
        vehiculos = self.concesionaria.get_vehiculos_disponibles()
        
        # Actualizar opciones de filtros
        marcas = sorted(list(set(v.marca for v in vehiculos)))
        modelos = sorted(list(set(v.modelo for v in vehiculos)))
        años = sorted(list(set(v.año for v in vehiculos)), reverse=True)
        colores = sorted(list(set(v.color for v in vehiculos)))
        
        self.marca_combo['values'] = [""] + marcas
        self.modelo_combo['values'] = [""] + modelos
        self.año_combo['values'] = [""] + [str(año) for año in años]
        self.color_combo['values'] = [""] + colores
        
        self.display_vehicles(vehiculos)
    
    def display_vehicles(self, vehiculos: List[Vehiculo]):
        """Muestra los vehículos en el catálogo"""
        # Limpiar catálogo
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        self.vehiculos_mostrados = vehiculos
        
        if not vehiculos:
            # Mostrar mensaje de no hay vehículos
            no_vehicles_label = tk.Label(
                self.scrollable_frame,
                text="No se encontraron vehículos con los filtros aplicados",
                font=self.config.get_font("body"),
                fg=self.config.get_color("text_light"),
                bg=self.config.get_color("background")
            )
            no_vehicles_label.pack(pady=50)
            return
        
        # Crear grid de vehículos
        for i, vehiculo in enumerate(vehiculos):
            row = i // 3
            col = i % 3
            
            vehicle_card = self.create_vehicle_card(vehiculo)
            vehicle_card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        # Configurar grid
        for i in range((len(vehiculos) + 2) // 3):
            self.scrollable_frame.grid_rowconfigure(i, weight=1)
        for i in range(3):
            self.scrollable_frame.grid_columnconfigure(i, weight=1)
    
    def create_vehicle_card(self, vehiculo: Vehiculo) -> tk.Frame:
        """Crea una tarjeta para mostrar un vehículo"""
        card = tk.Frame(
            self.scrollable_frame,
            bg=self.config.get_color("white"),
            relief="solid",
            bd=1
        )
        
        # Imagen (placeholder)
        image_frame = tk.Frame(card, bg=self.config.get_color("gray_light"), height=150)
        image_frame.pack(fill="x", padx=10, pady=10)
        image_frame.pack_propagate(False)
        
        # Información del vehículo
        info_frame = tk.Frame(card, bg=self.config.get_color("white"))
        info_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        # Título
        title_label = tk.Label(
            info_frame,
            text=vehiculo.descripcion_completa,
            font=self.config.get_font("subtitle"),
            fg=self.config.get_color("primary"),
            bg=self.config.get_color("white")
        )
        title_label.pack(anchor="w")
        
        # Precio
        price_label = tk.Label(
            info_frame,
            text=vehiculo.precio_formateado,
            font=self.config.get_font("body"),
            fg=self.config.get_color("success"),
            bg=self.config.get_color("white")
        )
        price_label.pack(anchor="w", pady=(5, 0))
        
        # Atributos específicos
        atributos = vehiculo.get_atributos_especificos() if vehiculo else {}
        if atributos:
            for key, value in atributos.items():
                attr_label = tk.Label(
                    card,
                    text=f"{key.title()}: {value}",
                    font=self.config.get_font("small"),
                    fg=self.config.get_color("text_light"),
                    bg=self.config.get_color("white")
                )
                attr_label.pack(anchor="w")
        # Botón de acción solo si no es modo público
        if not self.public_mode:
            action_button = tk.Button(
                card,
                text="Comprar" if self.concesionaria.get_usuario_actual() and self.concesionaria.get_usuario_actual().get_tipo_usuario() == "cliente" else "Vender",
                font=self.config.get_font("button"),
                fg=self.config.get_color("white"),
                bg=self.config.get_color("success"),
                relief="flat",
                command=lambda: self.on_vehicle_action(vehiculo)
            )
            action_button.pack(fill="x", padx=10, pady=(0, 10))
        return card
    
    def on_vehicle_action(self, vehiculo: Vehiculo):
        """Maneja la acción de compra/venta de un vehículo"""
        usuario = self.concesionaria.get_usuario_actual()
        tipo_usuario = usuario.get_tipo_usuario()
        
        if tipo_usuario == "cliente":
            # Cliente compra
            if messagebox.askyesno("Confirmar Compra", 
                                 f"¿Desea comprar el vehículo {vehiculo.descripcion_completa} por {vehiculo.precio_formateado}?"):
                transaccion = self.concesionaria.realizar_compra(vehiculo.id_vehiculo, usuario.id_persona)
                if transaccion:
                    messagebox.showinfo("Éxito", "Compra realizada exitosamente")
                    self.data_manager.save_all_data()
                    self.load_vehicles()
                else:
                    messagebox.showerror("Error", "No se pudo realizar la compra")
        
        elif tipo_usuario == "empleado":
            # Empleado vende - necesitamos seleccionar cliente
            self.show_client_selection(vehiculo)
    
    def show_client_selection(self, vehiculo: Vehiculo):
        """Muestra la selección de cliente para una venta"""
        # Crear ventana de selección de cliente
        client_window = tk.Toplevel(self.parent)
        client_window.title("Seleccionar Cliente")
        client_window.geometry("400x300")
        client_window.configure(bg=self.config.get_color("background"))
        
        # Lista de clientes
        clientes = list(self.concesionaria.clientes.values())
        
        if not clientes:
            messagebox.showwarning("Advertencia", "No hay clientes registrados")
            client_window.destroy()
            return
        
        # Crear lista
        listbox = tk.Listbox(client_window, font=self.config.get_font("body"))
        listbox.pack(expand=True, fill="both", padx=20, pady=20)
        
        for cliente in clientes:
            listbox.insert(tk.END, f"{cliente.id_persona} - {cliente.nombre_completo}")
        
        def on_client_select():
            selection = listbox.curselection()
            if selection:
                cliente = clientes[selection[0]]
                if messagebox.askyesno("Confirmar Venta", 
                                     f"¿Vender {vehiculo.descripcion_completa} a {cliente.nombre_completo} por {vehiculo.precio_formateado}?"):
                    transaccion = self.concesionaria.realizar_venta(
                        vehiculo.id_vehiculo, cliente.id_persona, 
                        self.concesionaria.get_usuario_actual().id_persona
                    )
                    if transaccion:
                        messagebox.showinfo("Éxito", "Venta realizada exitosamente")
                        self.data_manager.save_all_data()
                        self.load_vehicles()
                        client_window.destroy()
                    else:
                        messagebox.showerror("Error", "No se pudo realizar la venta")
        
        # Botón de confirmar
        confirm_button = tk.Button(
            client_window,
            text="Confirmar Venta",
            font=self.config.get_font("button"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("success"),
            relief="flat",
            command=on_client_select
        )
        confirm_button.pack(pady=10)
    
    def on_search(self, event=None):
        """Maneja la búsqueda de vehículos con función hash mejorada"""
        termino = self.search_entry.get().strip()
        if termino:
            # Búsqueda hash mejorada - buscar en marca y modelo
            vehiculos = self.concesionaria.buscar_vehiculo(termino)
            self.display_vehicles(vehiculos)
            
            # Mostrar contador de resultados
            if hasattr(self, 'results_label'):
                self.results_label.config(text=f"Resultados: {len(vehiculos)} vehículos encontrados")
        else:
            # Si no hay término de búsqueda, aplicar filtros normales
            self.apply_filters()
    
    def setup_search_with_hash(self, filters_frame):
        """Configura la búsqueda con función hash mejorada"""
        # Frame de búsqueda
        search_frame = tk.Frame(filters_frame, bg=self.config.get_color("background"))
        search_frame.pack(fill="x", padx=10, pady=(10, 0))
        
        # Etiqueta de búsqueda
        tk.Label(
            search_frame,
            text="🔍 Búsqueda Hash (Marca/Modelo):",
            font=self.config.get_font("body"),
            fg=self.config.get_color("text"),
            bg=self.config.get_color("background")
        ).pack(side="left", padx=(0, 10))
        
        # Campo de búsqueda
        self.search_entry = ttk.Entry(
            search_frame,
            font=self.config.get_font("body"),
            width=30
        )
        self.search_entry.pack(side="left", padx=(0, 10))
        self.search_entry.bind('<KeyRelease>', self.on_search)
        self.search_entry.bind('<Return>', self.on_search)
        
        # Botón de búsqueda
        search_button = tk.Button(
            search_frame,
            text="Buscar",
            font=self.config.get_font("small"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("primary"),
            relief="flat",
            command=self.on_search
        )
        search_button.pack(side="left", padx=(0, 10))
        
        # Botón de limpiar
        clear_search_button = tk.Button(
            search_frame,
            text="Limpiar",
            font=self.config.get_font("small"),
            fg=self.config.get_color("white"),
            bg=self.config.get_color("accent"),
            relief="flat",
            command=self.clear_search
        )
        clear_search_button.pack(side="left")
        
        # Etiqueta de resultados
        self.results_label = tk.Label(
            search_frame,
            text="",
            font=self.config.get_font("small"),
            fg=self.config.get_color("text_light"),
            bg=self.config.get_color("background")
        )
        self.results_label.pack(side="right")
    
    def clear_search(self):
        """Limpia la búsqueda y recarga todos los vehículos"""
        self.search_entry.delete(0, tk.END)
        self.results_label.config(text="")
        self.load_vehicles()
    
    def apply_filters(self):
        """Aplica los filtros seleccionados"""
        filtros = {}
        
        # Filtros básicos
        if self.marca_var.get():
            filtros['marca'] = self.marca_var.get()
        if self.modelo_var.get():
            filtros['modelo'] = self.modelo_var.get()
        if self.año_var.get():
            filtros['año'] = self.año_var.get()
        if self.color_var.get():
            filtros['color'] = self.color_var.get()
        if self.tipo_var.get():
            filtros['tipo_vehiculo'] = self.tipo_var.get()
        if self.precio_min_var.get():
            filtros['precio_min'] = self.precio_min_var.get()
        if self.precio_max_var.get():
            filtros['precio_max'] = self.precio_max_var.get()
        
        # Aplicar filtros
        vehiculos = self.concesionaria.filtrar_vehiculos(filtros)
        self.display_vehicles(vehiculos)
    
    def clear_filters(self):
        """Limpia todos los filtros"""
        self.marca_var.set("")
        self.modelo_var.set("")
        self.año_var.set("")
        self.color_var.set("")
        self.tipo_var.set("")
        self.precio_min_var.set("")
        self.precio_max_var.set("")
        self.search_entry.delete(0, tk.END)
        
        # Limpiar filtros específicos
        for widget in self.specific_filters_frame.winfo_children():
            widget.destroy()
        
        # Recargar vehículos
        self.load_vehicles()
    
    def on_tipo_change(self, event=None):
        """Maneja el cambio de tipo de vehículo"""
        # Limpiar filtros específicos
        for widget in self.specific_filters_frame.winfo_children():
            widget.destroy()
        
        tipo = self.tipo_var.get()
        
        if tipo == "automovil":
            self.setup_automovil_filters()
        elif tipo == "motocicleta":
            self.setup_motocicleta_filters()
        elif tipo == "camion":
            self.setup_camion_filters()
    
    def setup_automovil_filters(self):
        """Configura filtros específicos para automóviles"""
        # Puertas
        tk.Label(self.specific_filters_frame, text="Puertas:", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.puertas_var = tk.StringVar()
        puertas_combo = ttk.Combobox(self.specific_filters_frame, textvariable=self.puertas_var, 
                                    width=10, values=["", "2", "4", "5"])
        puertas_combo.pack(side="left", padx=(0, 20))
        
        # Combustible
        tk.Label(self.specific_filters_frame, text="Combustible:", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.combustible_var = tk.StringVar()
        combustible_combo = ttk.Combobox(self.specific_filters_frame, textvariable=self.combustible_var, 
                                        width=15, values=["", "gasolina", "diesel", "eléctrico", "híbrido"])
        combustible_combo.pack(side="left")
    
    def setup_motocicleta_filters(self):
        """Configura filtros específicos para motocicletas"""
        # Cilindrada
        tk.Label(self.specific_filters_frame, text="Cilindrada (cc):", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.cilindrada_var = tk.StringVar()
        cilindrada_entry = ttk.Entry(self.specific_filters_frame, textvariable=self.cilindrada_var, width=10)
        cilindrada_entry.pack(side="left")
    
    def setup_camion_filters(self):
        """Configura filtros específicos para camiones"""
        # Carga
        tk.Label(self.specific_filters_frame, text="Carga (kg):", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.carga_var = tk.StringVar()
        carga_entry = ttk.Entry(self.specific_filters_frame, textvariable=self.carga_var, width=10)
        carga_entry.pack(side="left", padx=(0, 20))
        
        # Ejes
        tk.Label(self.specific_filters_frame, text="Ejes:", 
                font=self.config.get_font("body"), fg=self.config.get_color("text"), 
                bg=self.config.get_color("background")).pack(side="left", padx=(0, 5))
        self.ejes_var = tk.StringVar()
        ejes_combo = ttk.Combobox(self.specific_filters_frame, textvariable=self.ejes_var, 
                                 width=10, values=["", "2", "3", "4"])
        ejes_combo.pack(side="left") 