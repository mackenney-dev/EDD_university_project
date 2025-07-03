"""
Módulo para los menús de usuario (cliente y empleado) - Versión modular
"""
import tkinter as tk
from tkinter import ttk, messagebox
from src.config import COLORS, FONTS, SPACING


class MenuUI:
    """Módulo para manejar los menús de usuario"""
    
    def __init__(self, app):
        self.app = app

    def show_user_menu(self, user_type):
        """Mostrar menú según el tipo de usuario"""
        if user_type == "cliente":
            self.show_cliente_menu()
        elif user_type == "empleado":
            self.show_empleado_menu()

    def show_cliente_menu(self):
        """Mostrar menú del cliente"""
        self.app.clear_content()
        
        # Actualizar header
        self._update_user_header("cliente")
        
        # Contenido principal
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True)

        # Header del panel
        panel_header = ttk.Frame(main_container, style="TFrame", padding=(SPACING['xxl'], SPACING['xl']))
        panel_header.pack(fill="x", pady=(0, SPACING['lg']))

        title_container = ttk.Frame(panel_header, style="TFrame")
        title_container.pack(expand=True)
        
        ttk.Label(title_container, text="🏠", 
                 font=(FONTS['family'], 42), 
                 background=COLORS['bg'],
                 foreground=COLORS['primary']).pack(pady=(0, SPACING['sm']))
        
        ttk.Label(title_container, text="PANEL DEL CLIENTE", 
                 font=(FONTS['family'], 36, "bold"), 
                 foreground=COLORS['text'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['xs']))
        
        ttk.Label(title_container, text="Gestiona tus compras y explora nuestro catálogo premium", 
                 font=(FONTS['family'], 14),
                 foreground=COLORS['text_light'],
                 background=COLORS['bg']).pack()

        # Tarjeta de balance
        if self.app.current_user:
            balance_card = ttk.Frame(main_container, style="Card.TFrame", padding=SPACING['xxl'])
            balance_card.pack(fill="x", padx=SPACING['xxl'], pady=SPACING['lg'])

            balance_content = ttk.Frame(balance_card, style="Card.TFrame")
            balance_content.pack(fill="x")

            ttk.Label(balance_content, text="💎", 
                     font=(FONTS['family'], 36), 
                     background=COLORS['card_bg']).pack(side="left", padx=(0, SPACING['xl']))

            balance_info = ttk.Frame(balance_content, style="Card.TFrame")
            balance_info.pack(side="left", fill="x", expand=True)

            ttk.Label(balance_info, text="💰 Balance Disponible", 
                     font=(FONTS['family'], 14, "bold"), 
                     foreground=COLORS['text'],
                     background=COLORS['card_bg']).pack(anchor="w", pady=(0, SPACING['xs']))
            
            ttk.Label(balance_info, text=f"${self.app.current_user['balance']:,.2f}", 
                     font=(FONTS['family'], 32, "bold"), 
                     foreground=COLORS['success'],
                     background=COLORS['card_bg']).pack(anchor="w")

        # Acciones principales
        actions_container = ttk.Frame(main_container, style="TFrame")
        actions_container.pack(fill="x", padx=SPACING['xxl'], pady=SPACING['lg'])

        ttk.Label(actions_container, text="🎯 ACCIONES PRINCIPALES", 
                 font=(FONTS['family'], 18, "bold"),
                 foreground=COLORS['primary'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['lg']))

        actions_grid = ttk.Frame(actions_container, style="TFrame")
        actions_grid.pack(fill="x")

        # Tarjeta de búsqueda
        search_card = ttk.Frame(actions_grid, style="Card.TFrame", padding=SPACING['xxl'])
        search_card.grid(row=0, column=0, padx=(0, SPACING['lg']), pady=SPACING['sm'], sticky="nsew")

        ttk.Label(search_card, text="🚗", 
                 font=(FONTS['family'], 60), 
                 background=COLORS['card_bg'],
                 foreground=COLORS['primary']).pack(pady=(0, SPACING['lg']))
        ttk.Label(search_card, text="BUSCAR VEHÍCULOS", 
                 font=(FONTS['family'], 18, "bold"), 
                 foreground=COLORS['text'],
                 background=COLORS['card_bg']).pack(pady=(0, SPACING['md']))
        ttk.Label(search_card, text="Explora nuestro catálogo premium\n• Automóviles de lujo\n• Motocicletas deportivas\n• Camiones comerciales", 
                 font=(FONTS['family'], 11), 
                 foreground=COLORS['text_light'],
                 background=COLORS['card_bg'],
                 justify="center").pack(pady=(0, SPACING['xl']))
        
        btn_browse = ttk.Button(search_card, text="🔍 Explorar Catálogo", 
                               style="Primary.TButton",
                               command=self.app.landing_ui.show_landing_page)
        btn_browse.pack(fill="x", ipady=10)

        # Tarjeta de historial
        history_card = ttk.Frame(actions_grid, style="Card.TFrame", padding=SPACING['xxl'])
        history_card.grid(row=0, column=1, padx=(SPACING['lg'], 0), pady=SPACING['sm'], sticky="nsew")

        ttk.Label(history_card, text="📊", 
                 font=(FONTS['family'], 60), 
                 background=COLORS['card_bg'],
                 foreground=COLORS['accent']).pack(pady=(0, SPACING['lg']))
        ttk.Label(history_card, text="MI HISTORIAL", 
                 font=(FONTS['family'], 18, "bold"), 
                 foreground=COLORS['text'],
                 background=COLORS['card_bg']).pack(pady=(0, SPACING['md']))
        ttk.Label(history_card, text="Revisa tus compras anteriores\n• Transacciones realizadas\n• Detalles de vehículos\n• Fechas y montos", 
                 font=(FONTS['family'], 11), 
                 foreground=COLORS['text_light'],
                 background=COLORS['card_bg'],
                 justify="center").pack(pady=(0, SPACING['xl']))
        
        btn_history = ttk.Button(history_card, text="📋 Ver Historial", 
                                style="Modern.TButton",
                                command=self.show_purchase_history)
        btn_history.pack(fill="x", ipady=10)

        # Configurar grid
        actions_grid.columnconfigure(0, weight=1)
        actions_grid.columnconfigure(1, weight=1)

        # Accesos rápidos
        quick_actions_container = ttk.Frame(main_container, style="TFrame")
        quick_actions_container.pack(fill="x", padx=SPACING['xxl'], pady=(SPACING['xl'], SPACING['lg']))

        ttk.Label(quick_actions_container, text="⚡ ACCESOS RÁPIDOS POR CATEGORÍA", 
                 font=(FONTS['family'], 18, "bold"),
                 foreground=COLORS['primary'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['lg']))

        quick_buttons_grid = ttk.Frame(quick_actions_container, style="TFrame")
        quick_buttons_grid.pack(fill="x")

        quick_actions = [
            ("🚗\nAUTOMÓVILES", self.app.landing_ui.show_landing_page, "Primary.TButton"),
            ("🏍️\nMOTOCICLETAS", self.app.landing_ui.show_landing_page, "Success.TButton"),
            ("🚛\nCAMIONES", self.app.landing_ui.show_landing_page, "Modern.TButton")
        ]

        for i, (text, command, style) in enumerate(quick_actions):
            btn = ttk.Button(quick_buttons_grid, text=text, 
                            style=style,
                            command=command)
            btn.grid(row=0, column=i, padx=SPACING['md'], sticky="ew", ipady=10)

        for i in range(3):
            quick_buttons_grid.columnconfigure(i, weight=1)

    def show_empleado_menu(self):
        """Mostrar menú del empleado"""
        self.app.clear_content()
        
        # Actualizar header
        self._update_user_header("empleado")
        
        # Contenido principal
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True)

        # Header del panel
        panel_header = ttk.Frame(main_container, style="TFrame", padding=(SPACING['xxl'], SPACING['xl']))
        panel_header.pack(fill="x", pady=(0, SPACING['lg']))

        title_container = ttk.Frame(panel_header, style="TFrame")
        title_container.pack(expand=True)
        
        ttk.Label(title_container, text="💼", 
                 font=(FONTS['family'], 42), 
                 background=COLORS['bg'],
                 foreground=COLORS['primary']).pack(pady=(0, SPACING['sm']))
        
        ttk.Label(title_container, text="PANEL DEL EMPLEADO", 
                 font=(FONTS['family'], 36, "bold"), 
                 foreground=COLORS['text'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['xs']))
        
        ttk.Label(title_container, text="Gestiona ventas y atiende a clientes de manera eficiente", 
                 font=(FONTS['family'], 14),
                 foreground=COLORS['text_light'],
                 background=COLORS['bg']).pack()

        # Funciones principales
        main_actions_container = ttk.Frame(main_container, style="TFrame")
        main_actions_container.pack(fill="x", padx=SPACING['xxl'], pady=SPACING['lg'])

        ttk.Label(main_actions_container, text="🎯 FUNCIONES PRINCIPALES", 
                 font=(FONTS['family'], 18, "bold"),
                 foreground=COLORS['primary'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['lg']))

        main_cards_grid = ttk.Frame(main_actions_container, style="TFrame")
        main_cards_grid.pack(fill="x")

        # Tarjeta de ventas
        sales_card = ttk.Frame(main_cards_grid, style="Card.TFrame", padding=SPACING['xxl'])
        sales_card.grid(row=0, column=0, padx=(0, SPACING['lg']), pady=SPACING['sm'], sticky="nsew")

        ttk.Label(sales_card, text="💰", 
                 font=(FONTS['family'], 56), 
                 background=COLORS['card_bg'],
                 foreground=COLORS['success']).pack(pady=(0, SPACING['lg']))
        
        ttk.Label(sales_card, text="GESTIONAR VENTAS", 
                 font=(FONTS['family'], 18, "bold"), 
                 foreground=COLORS['text'],
                 background=COLORS['card_bg']).pack(pady=(0, SPACING['md']))
        
        ttk.Label(sales_card, text="Accede al catálogo completo\npara vender vehículos", 
                 font=FONTS['card_text'], 
                 foreground=COLORS['text_light'],
                 background=COLORS['card_bg'],
                 justify="center").pack(pady=(0, SPACING['xl']))
        
        btn_sell = ttk.Button(sales_card, text="🚀 Ir a Ventas", 
                             style="Success.TButton",
                             command=self.app.landing_ui.show_landing_page)
        btn_sell.pack(fill="x", ipady=8)

        # Tarjeta de clientes
        clients_card = ttk.Frame(main_cards_grid, style="Card.TFrame", padding=SPACING['xxl'])
        clients_card.grid(row=0, column=1, padx=(SPACING['lg'], 0), pady=SPACING['sm'], sticky="nsew")

        ttk.Label(clients_card, text="👥", 
                 font=(FONTS['family'], 56), 
                 background=COLORS['card_bg'],
                 foreground=COLORS['accent']).pack(pady=(0, SPACING['lg']))
        
        ttk.Label(clients_card, text="GESTIÓN DE CLIENTES", 
                 font=(FONTS['family'], 18, "bold"), 
                 foreground=COLORS['text'],
                 background=COLORS['card_bg']).pack(pady=(0, SPACING['md']))
        
        ttk.Label(clients_card, text="Consulta la base de datos\nde clientes registrados", 
                 font=FONTS['card_text'], 
                 foreground=COLORS['text_light'],
                 background=COLORS['card_bg'],
                 justify="center").pack(pady=(0, SPACING['xl']))
        
        btn_clients = ttk.Button(clients_card, text="📋 Ver Clientes", 
                                style="Modern.TButton",
                                command=self.show_clients_list)
        btn_clients.pack(fill="x", ipady=8)

        # Configurar grid
        main_cards_grid.columnconfigure(0, weight=1)
        main_cards_grid.columnconfigure(1, weight=1)

        # Accesos rápidos
        quick_access_container = ttk.Frame(main_container, style="TFrame")
        quick_access_container.pack(fill="x", padx=SPACING['xxl'], pady=(SPACING['xl'], SPACING['lg']))

        ttk.Label(quick_access_container, text="⚡ ACCESOS RÁPIDOS POR CATEGORÍA", 
                 font=(FONTS['family'], 18, "bold"),
                 foreground=COLORS['primary'],
                 background=COLORS['bg']).pack(pady=(0, SPACING['lg']))

        quick_buttons_grid = ttk.Frame(quick_access_container, style="TFrame")
        quick_buttons_grid.pack(fill="x")

        quick_actions = [
            ("🚗\nAUTOMÓVILES", self.app.landing_ui.show_landing_page, "Primary.TButton"),
            ("🏍️\nMOTOCICLETAS", self.app.landing_ui.show_landing_page, "Success.TButton"),
            ("🚛\nCAMIONES", self.app.landing_ui.show_landing_page, "Modern.TButton")
        ]

        for i, (text, command, style) in enumerate(quick_actions):
            btn = ttk.Button(quick_buttons_grid, text=text, 
                            style=style,
                            command=command)
            btn.grid(row=0, column=i, padx=SPACING['md'], sticky="ew", ipady=10)

        for i in range(3):
            quick_buttons_grid.columnconfigure(i, weight=1)

        # Información del empleado
        employee_info_container = ttk.Frame(main_container, style="TFrame")
        employee_info_container.pack(fill="x", padx=SPACING['xxl'], pady=SPACING['lg'])

        employee_card = ttk.Frame(employee_info_container, style="Card.TFrame", padding=SPACING['xl'])
        employee_card.pack(fill="x")

        employee_content = ttk.Frame(employee_card, style="Card.TFrame")
        employee_content.pack(fill="x")

        ttk.Label(employee_content, text="👨‍💼", 
                 font=(FONTS['family'], 36), 
                 background=COLORS['card_bg']).pack(side="left", padx=(0, SPACING['xl']))

        employee_info = ttk.Frame(employee_content, style="Card.TFrame")
        employee_info.pack(side="left", fill="x", expand=True)

        if self.app.current_user:
            ttk.Label(employee_info, text=f"👤 {self.app.current_user['nombre']} {self.app.current_user['apellido']}", 
                     font=(FONTS['family'], 16, "bold"), 
                     foreground=COLORS['text'],
                     background=COLORS['card_bg']).pack(anchor="w", pady=(0, SPACING['xs']))
            
            ttk.Label(employee_info, text=f"📋 Cargo: {self.app.current_user['puesto']}", 
                     font=FONTS['card_text'], 
                     foreground=COLORS['text_light'],
                     background=COLORS['card_bg']).pack(anchor="w")
            
            ttk.Label(employee_info, text=f"🆔 ID: {self.app.current_user['user_id']}", 
                     font=FONTS['card_text'], 
                     foreground=COLORS['text_light'],
                     background=COLORS['card_bg']).pack(anchor="w")

    def _update_user_header(self, user_type):
        """Actualizar header con información del usuario"""
        for widget in self.app.menu_frame.winfo_children():
            widget.destroy()
        
        user_info_frame = ttk.Frame(self.app.menu_frame, style="Header.TFrame")
        user_info_frame.pack(side="left", padx=(0, SPACING['lg']))
        
        if self.app.current_user:
            if user_type == "cliente":
                user_name = ttk.Label(user_info_frame, 
                                     text=f"👤 {self.app.current_user['nombre']} {self.app.current_user['apellido']}", 
                                     style="Title.TLabel")
                user_name.pack()
                
                user_balance = ttk.Label(user_info_frame, 
                                        text=f"💰 ${self.app.current_user['balance']:,.2f}", 
                                        font=(FONTS['family'], 11, "bold"),
                                        background=COLORS['header_bg'], 
                                        foreground="#93c5fd")
                user_balance.pack()
            else:  # empleado
                user_name = ttk.Label(user_info_frame, 
                                     text=f"👨‍💼 {self.app.current_user['nombre']} {self.app.current_user['apellido']}", 
                                     style="Title.TLabel")
                user_name.pack()
                
                user_role = ttk.Label(user_info_frame, 
                                     text=f"📋 {self.app.current_user['puesto']}", 
                                     font=(FONTS['family'], 11),
                                     background=COLORS['header_bg'], 
                                     foreground="#93c5fd")
                user_role.pack()
        
        btn_logout = ttk.Button(self.app.menu_frame, text="Cerrar Sesión", 
                               style="Modern.TButton",
                               command=self.app.logout)
        btn_logout.pack(side="left")

    def show_purchase_history(self):
        """Mostrar historial real de compras o ventas"""
        import pandas as pd
        self.app.clear_content()
        main_container = ttk.Frame(self.app.content_frame, style="TFrame")
        main_container.pack(fill="both", expand=True)
        user = self.app.current_user
        user_type = self.app.user_type
        ttk.Label(main_container, text="📋 Historial de Transacciones", font=(FONTS['family'], 24, "bold"), foreground=COLORS['primary'], background=COLORS['bg']).pack(pady=(SPACING['xl'], SPACING['md']))
        # Botón volver al menú
        def volver_menu():
            self.app.show_menu(user_type)
        ttk.Button(main_container, text="⬅️ Volver al Menú", style="Modern.TButton", command=volver_menu).pack(anchor="w", padx=SPACING['xl'], pady=(0, SPACING['md']))
        if not user or 'user_id' not in user:
            ttk.Label(main_container, text="Debes iniciar sesión para ver el historial.", font=FONTS['card_text'], foreground=COLORS['danger']).pack(pady=SPACING['lg'])
            return
        try:
            df = pd.read_csv('transacciones.csv')
            if user_type == "cliente":
                df = df[df['ID_Cliente'] == str(user['user_id'])]
            elif user_type == "empleado":
                df = df[df['ID_Empleado'] == str(user['user_id'])]
            if df.empty:
                ttk.Label(main_container, text="No hay transacciones registradas.", font=FONTS['card_text'], foreground=COLORS['text_light']).pack(pady=SPACING['lg'])
                return
            # Tabla de historial
            tree = ttk.Treeview(main_container, columns=("Fecha", "Tipo", "Vehículo", "Monto"), show="headings")
            tree.heading("Fecha", text="Fecha")
            tree.heading("Tipo", text="Tipo")
            tree.heading("Vehículo", text="Vehículo")
            tree.heading("Monto", text="Monto")
            for _, row in df.iterrows():
                vehiculo = f"{str(row['Tipo_Vehiculo']).title()} #{row['ID_Vehiculo']}"
                tree.insert("", "end", values=(row['Fecha'], row['Tipo'], vehiculo, f"${row['Monto']:,.2f}"))
            tree.pack(fill="both", expand=True, padx=SPACING['xl'], pady=SPACING['md'])
        except Exception as e:
            ttk.Label(main_container, text=f"Error cargando historial: {e}", font=FONTS['card_text'], foreground=COLORS['danger']).pack(pady=SPACING['lg'])

    def show_clients_list(self):
        """Mostrar lista de clientes (placeholder)"""
        messagebox.showinfo("Clientes", "Funcionalidad de lista de clientes en desarrollo.") 