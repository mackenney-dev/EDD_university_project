#!/usr/bin/env python3
"""
ChileAutos - Sistema de Concesionaria de Vehículos
Archivo principal que orquesta la aplicación
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

# Agregar el directorio raíz al path para importaciones
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.ui.login_window import LoginWindow
from src.data.data_manager import DataManager
from utils.config import Config

def main():
    """Función principal que inicia la aplicación"""
    try:
        # Inicializar configuración
        config = Config()
        
        # Inicializar gestor de datos
        data_manager = DataManager()
        
        # Cargar datos desde CSV
        print("📂 Cargando datos desde CSV...")
        data_manager.load_all_data()
        
        # Crear ventana principal
        root = tk.Tk()
        root.title("ChileAutos - Sistema de Concesionaria")
        root.geometry("1200x800")
        root.configure(bg=config.get_color("background"))
        root.eval('tk::PlaceWindow . center')
        
        # Iniciar con ventana principal (catálogo público)
        from src.ui.main_window import MainWindow
        main_window = MainWindow(root, data_manager, config)
        main_window.show()
        
        # Ejecutar aplicación
        root.mainloop()
        
    except Exception as e:
        messagebox.showerror("Error", f"Error al iniciar la aplicación: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main() 