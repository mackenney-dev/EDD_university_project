"""
ChileAutos - Sistema Modular de Concesionaria
Versión Refactorizada con Parquet y Análisis de Búsqueda
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox, ttk
import pandas as pd
from datetime import datetime

# Agregar el directorio raíz al path para imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data.data_manager import DataManager
from src.data.search_engine import HashSearchEngine
from src.data.search_analyzer import SearchAnalyzer
from src.data.parquet_manager import ParquetManager
from src.ui.login_window import LoginWindow
from src.ui.main_window import MainWindow

class ChileAutosModular:
    """
    Sistema principal modular de ChileAutos con funcionalidades avanzadas.
    
    Este sistema implementa:
    - Gestión dual de datos (CSV y Parquet)
    - Motor de búsqueda con índices hash
    - Análisis de rendimiento de búsqueda
    - Migración automática de datos
    - Interfaz modular y extensible
    """
    
    def __init__(self):
        """Inicializa el sistema modular"""
        self.root = tk.Tk()
        self.root.title("ChileAutos - Sistema Modular")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Configurar icono y estilo
        self._setup_ui()
        
        # Inicializar componentes del sistema
        self._initialize_components()
        
        # Configurar menú principal
        self._setup_main_menu()
    
    def _setup_ui(self):
        """Configura la interfaz de usuario principal"""
        # Configurar estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores
        self.root.configure(bg='#2c3e50')
        
        # Configurar fuente
        default_font = ('Segoe UI', 10)
        self.root.option_add('*Font', default_font)
    
    def _initialize_components(self):
        """Inicializa todos los componentes del sistema"""
        print("Inicializando componentes del sistema...")
        
        # Inicializar gestor de datos
        self.data_manager = DataManager(use_parquet=True)
        self.data_manager.initialize_data()
        
        # Inicializar motor de búsqueda
        self.search_engine = HashSearchEngine()
        
        # Inicializar analizador de búsqueda
        self.search_analyzer = SearchAnalyzer(self.search_engine)
        
        # Inicializar gestor de Parquet
        self.parquet_manager = ParquetManager()
        
        print("Componentes inicializados correctamente")
    
    def _setup_main_menu(self):
        """Configura el menú principal del sistema"""
        # Crear frame principal
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título principal
        title_label = tk.Label(
            main_frame,
            text="ChileAutos - Sistema Modular",
            font=('Segoe UI', 24, 'bold'),
            fg='white',
            bg='#2c3e50'
        )
        title_label.pack(pady=(0, 30))
        
        # Frame para botones
        buttons_frame = tk.Frame(main_frame, bg='#2c3e50')
        buttons_frame.pack()
        
        # Botones principales
        buttons = [
            ("🚗 Iniciar Sistema", self._start_system, '#3498db'),
            ("📊 Análisis de Búsqueda", self._show_search_analysis, '#e74c3c'),
            ("🔄 Migrar a Parquet", self._migrate_to_parquet, '#f39c12'),
            ("📈 Estadísticas del Sistema", self._show_system_stats, '#9b59b6'),
            ("🔧 Configuración", self._show_configuration, '#34495e'),
            ("❌ Salir", self._exit_system, '#e74c3c')
        ]
        
        for text, command, color in buttons:
            btn = tk.Button(
                buttons_frame,
                text=text,
                command=command,
                font=('Segoe UI', 12, 'bold'),
                bg=color,
                fg='white',
                relief=tk.FLAT,
                padx=30,
                pady=15,
                cursor='hand2'
            )
            btn.pack(pady=10, fill=tk.X)
            
            # Efectos hover
            btn.bind('<Enter>', lambda e, b=btn: b.configure(bg=self._lighten_color(color)))
            btn.bind('<Leave>', lambda e, b=btn, c=color: b.configure(bg=c))
    
    def _lighten_color(self, color):
        """Clarifica un color para efectos hover"""
        # Implementación simple de aclarado de color
        return color
    
    def _start_system(self):
        """Inicia el sistema principal"""
        try:
            # Ocultar ventana principal
            self.root.withdraw()
            
            # Importar configuración
            from utils.config import Config
            config = Config()
            
            # Iniciar sistema de login
            login_window = LoginWindow(self.root, self.data_manager, config)
            
            # Mostrar ventana principal nuevamente
            self.root.deiconify()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error iniciando sistema: {str(e)}")
            self.root.deiconify()
    
    def _show_search_analysis(self):
        """Muestra el análisis de búsqueda"""
        try:
            # Obtener datos de vehículos
            vehiculos_df = self.data_manager.get_dataframe_vehiculos()
            
            if vehiculos_df.empty:
                messagebox.showwarning("Advertencia", "No hay datos de vehículos para analizar")
                return
            
            # Generar consultas de ejemplo
            consultas_ejemplo = self.search_analyzer.generar_consultas_ejemplo(vehiculos_df)
            
            # Realizar análisis completo
            resultados = self.search_analyzer.analizar_rendimiento_completo(
                vehiculos_df, consultas_ejemplo
            )
            
            # Mostrar resultados en una nueva ventana
            self._show_analysis_results(resultados)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error en análisis de búsqueda: {str(e)}")
    
    def _show_analysis_results(self, resultados):
        """Muestra los resultados del análisis en una ventana"""
        # Crear ventana de resultados
        results_window = tk.Toplevel(self.root)
        results_window.title("Análisis de Rendimiento de Búsqueda")
        results_window.geometry("800x600")
        results_window.configure(bg='#2c3e50')
        
        # Crear notebook para pestañas
        notebook = ttk.Notebook(results_window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Pestaña de resumen
        summary_frame = tk.Frame(notebook, bg='white')
        notebook.add(summary_frame, text="Resumen")
        
        # Mostrar estadísticas generales
        stats = resultados['estadisticas_generales']
        if stats:
            summary_text = f"""
ANÁLISIS DE RENDIMIENTO DE BÚSQUEDA
====================================

Fecha: {resultados['fecha_analisis']}
Total de vehículos: {resultados['total_vehiculos']}
Consultas analizadas: {resultados['consultas_analizadas']}

ESTADÍSTICAS GENERALES:
- Tiempo promedio hash: {stats['tiempo_promedio_hash']:.6f} segundos
- Tiempo promedio lineal: {stats['tiempo_promedio_lineal']:.6f} segundos
- Mejora promedio: {stats['mejora_promedio']:.2f}%
- Consultas consistentes: {stats['consultas_consistentes']}/{stats['total_consultas']}
- Porcentaje de consistencia: {stats['porcentaje_consistencia']:.1f}%

RECOMENDACIONES:
"""
            for recomendacion in resultados['recomendaciones']:
                summary_text += f"• {recomendacion}\n"
            
            text_widget = tk.Text(summary_frame, wrap=tk.WORD, font=('Consolas', 10))
            text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            text_widget.insert(tk.END, summary_text)
            text_widget.config(state=tk.DISABLED)
        
        # Pestaña de detalles
        details_frame = tk.Frame(notebook, bg='white')
        notebook.add(details_frame, text="Detalles por Consulta")
        
        # Crear treeview para detalles
        columns = ('Consulta', 'Mejor Algoritmo', 'Mejora (%)', 'Consistente')
        tree = ttk.Treeview(details_frame, columns=columns, show='headings')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Agregar datos
        for i, resultado in enumerate(resultados['resultados_por_consulta']):
            consulta = str(resultado['consulta'])[:50] + "..." if len(str(resultado['consulta'])) > 50 else str(resultado['consulta'])
            mejor_algoritmo = resultado['mejor_algoritmo']
            mejora = f"{resultado['mejora_rendimiento']:.2f}"
            consistente = "✓" if resultado['consistente'] else "✗"
            
            tree.insert('', tk.END, values=(consulta, mejor_algoritmo, mejora, consistente))
        
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Botón para guardar reporte
        save_btn = tk.Button(
            details_frame,
            text="💾 Guardar Reporte",
            command=lambda: self._save_analysis_report(resultados),
            bg='#27ae60',
            fg='white',
            font=('Segoe UI', 10, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        save_btn.pack(pady=10)
    
    def _save_analysis_report(self, resultados):
        """Guarda el reporte de análisis"""
        try:
            reporte = self.search_analyzer.generar_reporte(resultados)
            self.search_analyzer.guardar_reporte(resultados, "reporte_analisis_busqueda.txt")
            messagebox.showinfo("Éxito", "Reporte guardado como 'reporte_analisis_busqueda.txt'")
        except Exception as e:
            messagebox.showerror("Error", f"Error guardando reporte: {str(e)}")
    
    def _migrate_to_parquet(self):
        """Migra los datos a formato Parquet"""
        try:
            # Mostrar diálogo de confirmación
            result = messagebox.askyesno(
                "Migración a Parquet",
                "¿Desea migrar todos los archivos CSV a formato Parquet?\n\n"
                "Esto creará backups automáticos de los archivos originales."
            )
            
            if result:
                # Realizar migración
                resultados = self.parquet_manager.migrar_todos_los_csv()
                
                # Mostrar resultados
                mensaje = "Resultados de la migración:\n\n"
                for archivo, exito in resultados.items():
                    estado = "✓ Exitoso" if exito else "✗ Falló"
                    mensaje += f"{archivo}: {estado}\n"
                
                messagebox.showinfo("Migración Completada", mensaje)
                
        except Exception as e:
            messagebox.showerror("Error", f"Error en migración: {str(e)}")
    
    def _show_system_stats(self):
        """Muestra estadísticas del sistema"""
        try:
            # Obtener estadísticas
            stats_parquet = self.parquet_manager.obtener_estadisticas_todos()
            stats_search = self.search_engine.obtener_estadisticas_rendimiento()
            
            # Crear ventana de estadísticas
            stats_window = tk.Toplevel(self.root)
            stats_window.title("Estadísticas del Sistema")
            stats_window.geometry("700x500")
            stats_window.configure(bg='#2c3e50')
            
            # Crear notebook
            notebook = ttk.Notebook(stats_window)
            notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Pestaña de archivos Parquet
            parquet_frame = tk.Frame(notebook, bg='white')
            notebook.add(parquet_frame, text="Archivos Parquet")
            
            if stats_parquet:
                # Crear treeview para archivos
                columns = ('Archivo', 'Tamaño (MB)', 'Filas', 'Columnas', 'Compresión')
                tree = ttk.Treeview(parquet_frame, columns=columns, show='headings')
                
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=120)
                
                for archivo, stats in stats_parquet.items():
                    tree.insert('', tk.END, values=(
                        archivo,
                        f"{stats['tamaño_mb']:.2f}",
                        stats['num_filas'],
                        stats['num_columnas'],
                        stats['compression']
                    ))
                
                tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            else:
                tk.Label(parquet_frame, text="No hay archivos Parquet disponibles", 
                        font=('Segoe UI', 12)).pack(pady=50)
            
            # Pestaña de rendimiento de búsqueda
            search_frame = tk.Frame(notebook, bg='white')
            notebook.add(search_frame, text="Rendimiento de Búsqueda")
            
            if stats_search:
                # Crear treeview para estadísticas de búsqueda
                columns = ('Algoritmo', 'Consultas', 'Tiempo Promedio (s)', 'Tiempo Total (s)')
                tree = ttk.Treeview(search_frame, columns=columns, show='headings')
                
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=150)
                
                for algoritmo, stats in stats_search.items():
                    tree.insert('', tk.END, values=(
                        algoritmo,
                        stats['consultas'],
                        f"{stats['tiempo_promedio']:.6f}",
                        f"{stats['tiempo_total']:.6f}"
                    ))
                
                tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            else:
                tk.Label(search_frame, text="No hay estadísticas de búsqueda disponibles", 
                        font=('Segoe UI', 12)).pack(pady=50)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error obteniendo estadísticas: {str(e)}")
    
    def _show_configuration(self):
        """Muestra la configuración del sistema"""
        try:
            # Crear ventana de configuración
            config_window = tk.Toplevel(self.root)
            config_window.title("Configuración del Sistema")
            config_window.geometry("500x400")
            config_window.configure(bg='#2c3e50')
            
            # Frame principal
            main_frame = tk.Frame(config_window, bg='white')
            main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
            
            # Título
            tk.Label(main_frame, text="Configuración del Sistema", 
                    font=('Segoe UI', 16, 'bold')).pack(pady=(0, 20))
            
            # Opciones de configuración
            options_frame = tk.Frame(main_frame, bg='white')
            options_frame.pack(fill=tk.BOTH, expand=True)
            
            # Formato de datos
            tk.Label(options_frame, text="Formato de Datos:", 
                    font=('Segoe UI', 12, 'bold')).pack(anchor=tk.W, pady=(0, 5))
            
            data_format = tk.StringVar(value="parquet" if self.data_manager.use_parquet else "csv")
            tk.Radiobutton(options_frame, text="Parquet (Recomendado)", 
                          variable=data_format, value="parquet").pack(anchor=tk.W)
            tk.Radiobutton(options_frame, text="CSV", 
                          variable=data_format, value="csv").pack(anchor=tk.W)
            
            # Separador
            tk.Frame(options_frame, height=2, bg='#bdc3c7').pack(fill=tk.X, pady=20)
            
            # Botones de acción
            buttons_frame = tk.Frame(options_frame, bg='white')
            buttons_frame.pack(fill=tk.X, pady=20)
            
            tk.Button(buttons_frame, text="🔄 Migrar Datos", 
                     command=self._migrate_to_parquet,
                     bg='#3498db', fg='white', relief=tk.FLAT, padx=20, pady=10).pack(side=tk.LEFT, padx=5)
            
            tk.Button(buttons_frame, text="🧹 Limpiar Cache", 
                     command=self._clear_cache,
                     bg='#e74c3c', fg='white', relief=tk.FLAT, padx=20, pady=10).pack(side=tk.LEFT, padx=5)
            
            tk.Button(buttons_frame, text="💾 Guardar Configuración", 
                     command=lambda: self._save_configuration(data_format.get()),
                     bg='#27ae60', fg='white', relief=tk.FLAT, padx=20, pady=10).pack(side=tk.LEFT, padx=5)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error mostrando configuración: {str(e)}")
    
    def _clear_cache(self):
        """Limpia el cache del sistema"""
        try:
            self.search_engine.limpiar_cache()
            self.search_analyzer.limpiar_historial()
            messagebox.showinfo("Éxito", "Cache limpiado correctamente")
        except Exception as e:
            messagebox.showerror("Error", f"Error limpiando cache: {str(e)}")
    
    def _save_configuration(self, data_format):
        """Guarda la configuración del sistema"""
        try:
            # Aquí se implementaría la lógica para guardar la configuración
            messagebox.showinfo("Éxito", f"Configuración guardada: {data_format}")
        except Exception as e:
            messagebox.showerror("Error", f"Error guardando configuración: {str(e)}")
    
    def _exit_system(self):
        """Sale del sistema"""
        if messagebox.askyesno("Salir", "¿Está seguro de que desea salir del sistema?"):
            self.root.quit()
    
    def run(self):
        """Ejecuta el sistema principal"""
        try:
            # Centrar ventana
            self.root.update_idletasks()
            width = self.root.winfo_width()
            height = self.root.winfo_height()
            x = (self.root.winfo_screenwidth() // 2) - (width // 2)
            y = (self.root.winfo_screenheight() // 2) - (height // 2)
            self.root.geometry(f'{width}x{height}+{x}+{y}')
            
            # Ejecutar aplicación
            self.root.mainloop()
            
        except Exception as e:
            print(f"Error ejecutando sistema: {e}")
            sys.exit(1)

def main():
    """Función principal"""
    try:
        print("Iniciando ChileAutos - Sistema Modular...")
        app = ChileAutosModular()
        app.run()
    except Exception as e:
        print(f"Error iniciando aplicación: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 