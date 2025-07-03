"""
Utilidades avanzadas para el dashboard de administración
Módulo modular siguiendo las mejores prácticas de Python
"""
import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional, Any
import os

# Importar configuración
try:
    from src.config import COLORS, FONTS, SPACING
except ImportError:
    # Configuración por defecto si no se puede importar
    COLORS = {
        'primary': "#1e3a8a",
        'accent': "#3b82f6", 
        'success': "#10b981",
        'warning': "#f59e0b",
        'error': "#ef4444",
        'bg': "#f8fafc",
        'card_bg': "#ffffff",
        'text': "#1f2937",
        'text_light': "#6b7280"
    }
    FONTS = {
        'family': "Segoe UI",
        'card_title': ("Segoe UI", 18, "bold"),
        'card_text': ("Segoe UI", 12, "normal"),
        'small': ("Segoe UI", 10, "normal")
    }
    SPACING = {'lg': 24, 'md': 16, 'sm': 8}


class DashboardMetrics:
    """Clase para calcular métricas del dashboard"""
    
    def __init__(self, csv_manager):
        self.csv_manager = csv_manager
    
    def get_basic_metrics(self) -> Dict[str, Any]:
        """Obtener métricas básicas del sistema"""
        try:
            total_vehicles = 0
            total_value = 0.0
            vehicles_by_type = {}
            
            for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
                df = self.csv_manager.load_vehicles_from_csv(vehicle_type)
                if not df.empty:
                    count = len(df)
                    value = df['Precio'].sum()
                    total_vehicles += count
                    total_value += value
                    vehicles_by_type[vehicle_type] = count
            
            return {
                'total_vehicles': total_vehicles,
                'total_value': total_value,
                'avg_price': total_value / total_vehicles if total_vehicles > 0 else 0,
                'vehicles_by_type': vehicles_by_type
            }
        except Exception as e:
            print(f"Error calculando métricas básicas: {e}")
            return {
                'total_vehicles': 0,
                'total_value': 0.0,
                'avg_price': 0.0,
                'vehicles_by_type': {}
            }
    
    def get_financial_kpis(self) -> Dict[str, Any]:
        """Obtener KPIs financieros"""
        try:
            prices = []
            brands = {}
            
            for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
                df = self.csv_manager.load_vehicles_from_csv(vehicle_type)
                if not df.empty:
                    prices.extend(df['Precio'].tolist())
                    
                    # Contar por marca
                    brand_counts = df['Marca'].value_counts()
                    for brand, count in brand_counts.items():
                        brands[brand] = brands.get(brand, 0) + count
            
            if prices:
                return {
                    'max_price': max(prices),
                    'min_price': min(prices),
                    'price_range': max(prices) - min(prices),
                    'top_brands': dict(sorted(brands.items(), key=lambda x: x[1], reverse=True)[:5])
                }
            return {}
        except Exception as e:
            print(f"Error calculando KPIs financieros: {e}")
            return {}


class ChartGenerator:
    """Clase para generar gráficos del dashboard"""
    
    def __init__(self, csv_manager):
        self.csv_manager = csv_manager
    
    def create_bar_chart_data(self) -> Tuple[List[str], List[int]]:
        """Crear datos para gráfico de barras por tipo de vehículo"""
        try:
            labels = []
            values = []
            
            for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
                df = self.csv_manager.load_vehicles_from_csv(vehicle_type)
                if not df.empty:
                    labels.append(vehicle_type.title())
                    values.append(len(df))
            
            return labels, values
        except Exception as e:
            print(f"Error creando datos de gráfico de barras: {e}")
            return [], []
    
    def create_pie_chart_data(self) -> Tuple[List[str], List[int]]:
        """Crear datos para gráfico circular por marca"""
        try:
            brand_counts = {}
            
            for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
                df = self.csv_manager.load_vehicles_from_csv(vehicle_type)
                if not df.empty:
                    brand_counts_vehicle = df['Marca'].value_counts()
                    for brand, count in brand_counts_vehicle.items():
                        brand_counts[brand] = brand_counts.get(brand, 0) + count
            
            # Tomar solo las top 5 marcas
            top_brands = dict(sorted(brand_counts.items(), key=lambda x: x[1], reverse=True)[:5])
            
            return list(top_brands.keys()), list(top_brands.values())
        except Exception as e:
            print(f"Error creando datos de gráfico circular: {e}")
            return [], []


class QueryByExample:
    """Clase para implementar Query by Example"""
    
    def __init__(self, csv_manager):
        self.csv_manager = csv_manager
    
    def execute_query(self, criteria: Dict[str, str]) -> List[Tuple[Dict, str]]:
        """Ejecutar query by example con criterios dados"""
        try:
            results = []
            
            for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
                df = self.csv_manager.load_vehicles_from_csv(vehicle_type)
                if df.empty:
                    continue
                
                # Aplicar filtros
                filtered_df = df.copy()
                
                for field, value in criteria.items():
                    if not value or value.startswith('Ej:'):
                        continue
                    
                    if field == 'marca' and 'Marca' in filtered_df.columns:
                        filtered_df = filtered_df[filtered_df['Marca'].str.lower().str.contains(value.lower(), na=False)]
                    elif field == 'modelo' and 'Modelo' in filtered_df.columns:
                        filtered_df = filtered_df[filtered_df['Modelo'].str.lower().str.contains(value.lower(), na=False)]
                    elif field == 'año' and 'Año' in filtered_df.columns:
                        try:
                            year = int(value)
                            filtered_df = filtered_df[filtered_df['Año'] == year]
                        except ValueError:
                            continue
                    elif field == 'precio_min' and 'Precio' in filtered_df.columns:
                        try:
                            min_price = float(value)
                            filtered_df = filtered_df[filtered_df['Precio'] >= min_price]
                        except ValueError:
                            continue
                    elif field == 'precio_max' and 'Precio' in filtered_df.columns:
                        try:
                            max_price = float(value)
                            filtered_df = filtered_df[filtered_df['Precio'] <= max_price]
                        except ValueError:
                            continue
                    elif field == 'color' and 'Color' in filtered_df.columns:
                        filtered_df = filtered_df[filtered_df['Color'].str.lower().str.contains(value.lower(), na=False)]
                
                # Agregar resultados
                for _, row in filtered_df.iterrows():
                    results.append((row.to_dict(), vehicle_type))
            
            return results
        except Exception as e:
            print(f"Error ejecutando QBE: {e}")
            return []


class IndexManager:
    """Clase para manejar diferentes tipos de índices"""
    
    def __init__(self):
        self.index_type = "hash"
        self.index_cache = {}
    
    def set_index_type(self, index_type: str):
        """Establecer tipo de índice"""
        self.index_type = index_type
        self.index_cache.clear()  # Limpiar caché al cambiar tipo
    
    def get_index_description(self, index_type: str) -> str:
        """Obtener descripción del tipo de índice"""
        descriptions = {
            "hash": "Búsqueda ultra-rápida O(1) por clave exacta",
            "btree": "Búsqueda ordenada O(log n) con soporte para rangos",
            "gist": "Búsqueda por similitud y patrones complejos",
            "gin": "Búsqueda de texto completo con múltiples términos"
        }
        return descriptions.get(index_type, "Tipo de índice desconocido")
    
    def create_index(self, data: List[Dict], key_field: str) -> Dict:
        """Crear índice según el tipo seleccionado"""
        if self.index_type == "hash":
            return self._create_hash_index(data, key_field)
        elif self.index_type == "btree":
            return self._create_btree_index(data, key_field)
        elif self.index_type == "gist":
            return self._create_gist_index(data, key_field)
        elif self.index_type == "gin":
            return self._create_gin_index(data, key_field)
        else:
            return self._create_hash_index(data, key_field)  # Por defecto
    
    def _create_hash_index(self, data: List[Dict], key_field: str) -> Dict:
        """Crear índice hash"""
        index = {}
        for item in data:
            key = str(item.get(key_field, "")).lower()
            if key not in index:
                index[key] = []
            index[key].append(item)
        return index
    
    def _create_btree_index(self, data: List[Dict], key_field: str) -> Dict:
        """Crear índice B-tree (simulado)"""
        # En una implementación real, esto sería un árbol B
        # Aquí simulamos ordenando los datos
        sorted_data = sorted(data, key=lambda x: str(x.get(key_field, "")).lower())
        return {"sorted_data": sorted_data, "type": "btree"}
    
    def _create_gist_index(self, data: List[Dict], key_field: str) -> Dict:
        """Crear índice GiST (simulado)"""
        # GiST se usa para búsquedas por similitud
        # Aquí simulamos agrupando por similitud de texto
        groups = {}
        for item in data:
            key = str(item.get(key_field, "")).lower()
            # Agrupar por similitud (primeras 3 letras)
            group_key = key[:3] if len(key) >= 3 else key
            if group_key not in groups:
                groups[group_key] = []
            groups[group_key].append(item)
        return {"groups": groups, "type": "gist"}
    
    def _create_gin_index(self, data: List[Dict], key_field: str) -> Dict:
        """Crear índice GIN (simulado)"""
        # GIN se usa para búsquedas de texto completo
        # Aquí simulamos indexando por palabras individuales
        word_index = {}
        for item in data:
            text = str(item.get(key_field, "")).lower()
            words = text.split()
            for word in words:
                if word not in word_index:
                    word_index[word] = []
                word_index[word].append(item)
        return {"word_index": word_index, "type": "gin"}


class DashboardUI:
    """Clase para crear componentes de UI del dashboard"""
    
    @staticmethod
    def create_metric_card(parent, title: str, value: str, color: str) -> ttk.Frame:
        """Crear tarjeta de métrica"""
        card = ttk.Frame(parent, style="Card.TFrame", padding=SPACING['lg'])
        
        ttk.Label(card, text=title, 
                 font=FONTS['card_text'],
                 foreground=COLORS['text_light'],
                 background=COLORS['card_bg']).pack(anchor="w")
        
        ttk.Label(card, text=value, 
                 font=(FONTS['family'], 20, "bold"),
                 foreground=color,
                 background=COLORS['card_bg']).pack(anchor="w", pady=(SPACING['xs'], 0))
        
        return card
    
    @staticmethod
    def create_chart_button(parent, title: str, description: str, command) -> ttk.Frame:
        """Crear botón de gráfico"""
        frame = ttk.Frame(parent, style="Card.TFrame", padding=SPACING['md'])
        
        ttk.Label(frame, text=title, 
                 font=FONTS['card_title'],
                 foreground=COLORS['primary'],
                 background=COLORS['card_bg']).pack(pady=(0, SPACING['xs']))
        
        ttk.Label(frame, text=description, 
                 font=FONTS['small'],
                 foreground=COLORS['text_light'],
                 background=COLORS['card_bg'],
                 wraplength=150).pack(pady=(0, SPACING['sm']))
        
        ttk.Button(frame, text="Ver Gráfico", 
                  style="Modern.TButton",
                  command=command).pack(fill="x")
        
        return frame
    
    @staticmethod
    def create_qbe_field(parent, label: str, placeholder: str) -> Tuple[ttk.Frame, tk.StringVar]:
        """Crear campo de QBE"""
        field_frame = ttk.Frame(parent, style="TFrame")
        
        ttk.Label(field_frame, text=label, 
                 font=FONTS['card_text']).pack(anchor="w")
        
        var = tk.StringVar()
        entry = ttk.Entry(field_frame, textvariable=var, 
                         font=FONTS['card_text'], width=20)
        entry.pack(fill="x", pady=(SPACING['xs'], 0))
        entry.insert(0, placeholder)
        
        return field_frame, var


# Funciones de utilidad para exportar
def create_dashboard_components(csv_manager):
    """Crear componentes del dashboard"""
    return {
        'metrics': DashboardMetrics(csv_manager),
        'charts': ChartGenerator(csv_manager),
        'qbe': QueryByExample(csv_manager),
        'index_manager': IndexManager(),
        'ui': DashboardUI()
    }


def get_dashboard_data(csv_manager) -> Dict[str, Any]:
    """Obtener todos los datos necesarios para el dashboard"""
    components = create_dashboard_components(csv_manager)
    
    return {
        'basic_metrics': components['metrics'].get_basic_metrics(),
        'financial_kpis': components['metrics'].get_financial_kpis(),
        'bar_chart_data': components['charts'].create_bar_chart_data(),
        'pie_chart_data': components['charts'].create_pie_chart_data()
    } 