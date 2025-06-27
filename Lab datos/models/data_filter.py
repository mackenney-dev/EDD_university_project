import pandas as pd
import os
from typing import List, Tuple, Any, Optional


class DataFilter:
    """
    Clase mejorada que permite aplicar filtros a los archivos CSV existentes
    sin modificarlos, con integración completa para la GUI de concesionaria.
    """

    RUTAS_CSV = {
        "cliente": "clientes.csv",
        "empleado": "empleados.csv",
        "automovil": "automoviles.csv",
        "motocicleta": "motocicletas.csv",
        "camion": "camiones.csv",
        # Nuevas rutas para compatibilidad
        "automoviles": "automoviles.csv",
        "motocicletas": "motocicletas.csv",
        "camiones": "camiones.csv"
    }

    COLUMNAS_POR_TIPO = {
        "automoviles": ['ID', 'Marca', 'Modelo', 'Año', 'Color', 'Precio', 'Puertas', 'Combustible', 'Disponible'],
        "motocicletas": ['ID', 'Marca', 'Modelo', 'Año', 'Color', 'Precio', 'Cilindrada', 'Manubrio', 'Disponible'],
        "camiones": ['ID', 'Marca', 'Modelo', 'Año', 'Color', 'Precio', 'Carga_kg', 'Ejes', 'Disponible']
    }

    def __init__(self, clase: str, carpeta_csv: str = "."):
        """
        Inicializar el filtro de datos para una clase específica.
        
        Args:
            clase: Tipo de vehículo ('automoviles', 'motocicletas', 'camiones')
            carpeta_csv: Directorio donde se encuentran los archivos CSV
        """
        clase = clase.lower()
        if clase not in self.RUTAS_CSV:
            raise ValueError(f"Clase desconocida: {clase}. Clases disponibles: {list(self.RUTAS_CSV.keys())}")
        
        self.clase = clase
        self.carpeta_csv = carpeta_csv
        self.ruta = os.path.join(carpeta_csv, self.RUTAS_CSV[clase])
        self._df = None
        self._cargar()

    def _cargar(self):
        """Carga el CSV en un DataFrame solo lectura."""
        if os.path.exists(self.ruta):
            try:
                self._df = pd.read_csv(self.ruta)
                # Asegurar que la columna 'Disponible' existe
                if 'Disponible' not in self._df.columns and self.clase in ['automoviles', 'motocicletas', 'camiones']:
                    self._df['Disponible'] = True
                print(f"CSV cargado exitosamente: {self.ruta} ({len(self._df)} registros)")
            except Exception as e:
                print(f"Error al cargar CSV {self.ruta}: {e}")
                self._df = pd.DataFrame()
        else:
            print(f"Archivo CSV no encontrado: {self.ruta}")
            self._df = self._crear_df_vacio()

    def _crear_df_vacio(self) -> pd.DataFrame:
        """Crear un DataFrame vacío con las columnas apropiadas."""
        if self.clase in self.COLUMNAS_POR_TIPO:
            return pd.DataFrame(columns=self.COLUMNAS_POR_TIPO[self.clase])
        return pd.DataFrame()

    @property
    def df(self) -> pd.DataFrame:
        """Retorna una copia del DataFrame para evitar modificaciones accidentales."""
        if self._df is not None:
            return self._df.copy()
        return pd.DataFrame()

    def reload(self):
        """Recargar los datos desde el archivo CSV."""
        self._cargar()

    def get_available_vehicles(self) -> pd.DataFrame:
        """Obtener solo los vehículos disponibles."""
        df = self.df
        if 'Disponible' in df.columns:
            return df[df['Disponible'] == True]
        return df

    def get_unique_values(self, columna: str) -> List[Any]:
        """Obtener valores únicos de una columna específica."""
        df = self.df
        if df.empty or columna not in df.columns:
            return []
        return sorted(df[columna].dropna().unique().tolist())

    def get_column_stats(self, columna: str) -> dict:
        """Obtener estadísticas básicas de una columna numérica."""
        df = self.df
        if df.empty or columna not in df.columns:
            return {}
        
        if df[columna].dtype in ['int64', 'float64']:
            return {
                'min': df[columna].min(),
                'max': df[columna].max(),
                'mean': df[columna].mean(),
                'median': df[columna].median()
            }
        return {}

    def filter_by(self, atributo: str, operador: str, valor: Any) -> pd.DataFrame:
        """
        Aplicar un filtro simple a los datos.
        
        Args:
            atributo: Nombre de la columna a filtrar
            operador: Operador de comparación ('==', '!=', '>', '<', '>=', '<=', 'contains')
            valor: Valor a comparar
            
        Returns:
            DataFrame filtrado
        """
        df = self.df
        if df.empty or atributo not in df.columns:
            return pd.DataFrame()

        try:
            if operador == "==":
                return df[df[atributo] == valor]
            elif operador == "!=":
                return df[df[atributo] != valor]
            elif operador in (">", "<", ">=", "<="):
                # Asegurar que la columna es numérica
                if df[atributo].dtype not in ['int64', 'float64']:
                    try:
                        df[atributo] = pd.to_numeric(df[atributo], errors='coerce')
                    except:
                        return pd.DataFrame()
                return df.query(f"`{atributo}` {operador} @valor")
            elif operador == "contains":
                return df[df[atributo].astype(str).str.contains(str(valor), case=False, na=False)]
            elif operador == "between":
                # Valor debe ser una tupla (min, max)
                if isinstance(valor, (tuple, list)) and len(valor) == 2:
                    min_val, max_val = valor
                    return df[(df[atributo] >= min_val) & (df[atributo] <= max_val)]
        except Exception as e:
            print(f"Error al aplicar filtro: {e}")
        
        return pd.DataFrame()

    def filter_multiple(self, filtros: List[Tuple[str, str, Any]]) -> pd.DataFrame:
        """
        Aplicar múltiples filtros de forma encadenada.
        
        Args:
            filtros: Lista de tuplas (atributo, operador, valor)
            
        Returns:
            DataFrame con todos los filtros aplicados
        """
        df = self.df
        
        for atributo, operador, valor in filtros:
            if df.empty:
                break
            df = self._aplicar_filtro_a_df(df, atributo, operador, valor)
        
        return df

    def filter_by_dict(self, filtros_dict: dict) -> pd.DataFrame:
        """
        Aplicar filtros usando un diccionario de configuración.
        
        Args:
            filtros_dict: Diccionario con configuración de filtros
                Ejemplo: {
                    'marca': 'Toyota',
                    'año_min': 2020,
                    'precio_max': 20000,
                    'disponible': True
                }
        
        Returns:
            DataFrame filtrado
        """
        df = self.df
        
        for key, value in filtros_dict.items():
            if df.empty or value is None or value == "":
                continue
                
            if key == 'marca' and 'Marca' in df.columns and value != "Todas":
                df = df[df['Marca'] == value]
            elif key == 'año_min' and 'Año' in df.columns and value != "Todos":
                try:
                    año_min = int(value) if isinstance(value, str) else value
                    df = df[df['Año'] >= año_min]
                except (ValueError, TypeError):
                    continue
            elif key == 'precio_max' and 'Precio' in df.columns:
                try:
                    precio_max = float(value)
                    df = df[df['Precio'] <= precio_max]
                except (ValueError, TypeError):
                    continue
            elif key == 'combustible' and 'Combustible' in df.columns and value != "Todos":
                df = df[df['Combustible'] == value]
            elif key == 'cilindrada_min' and 'Cilindrada' in df.columns:
                try:
                    cilindrada_min = int(value)
                    df = df[df['Cilindrada'] >= cilindrada_min]
                except (ValueError, TypeError):
                    continue
            elif key == 'carga_min' and 'Carga_kg' in df.columns:
                try:
                    carga_min = float(value)
                    df = df[df['Carga_kg'] >= carga_min]
                except (ValueError, TypeError):
                    continue
            elif key == 'disponible' and 'Disponible' in df.columns:
                df = df[df['Disponible'] == bool(value)]
        
        return df

    def search_text(self, termino: str, columnas: Optional[List[str]] = None) -> pd.DataFrame:
        """
        Búsqueda de texto en columnas específicas.
        
        Args:
            termino: Término de búsqueda
            columnas: Lista de columnas donde buscar. Si es None, busca en Marca y Modelo
            
        Returns:
            DataFrame con resultados de la búsqueda
        """
        df = self.df
        if df.empty or not termino.strip():
            return df
        
        termino = termino.strip().lower()
        
        if columnas is None:
            columnas = ['Marca', 'Modelo']
        
        # Filtrar solo columnas que existen en el DataFrame
        columnas_existentes = [col for col in columnas if col in df.columns]
        
        if not columnas_existentes:
            return pd.DataFrame()
        
        # Crear condición de búsqueda que incluya cualquiera de las columnas
        condicion = pd.Series([False] * len(df), index=df.index)
        
        for columna in columnas_existentes:
            condicion |= df[columna].astype(str).str.lower().str.contains(termino, na=False)
        
        return df[condicion]

    def sort_by(self, columna: str, ascending: bool = True) -> pd.DataFrame:
        """
        Ordenar el DataFrame por una columna específica.
        
        Args:
            columna: Nombre de la columna por la cual ordenar
            ascending: True para orden ascendente, False para descendente
            
        Returns:
            DataFrame ordenado
        """
        df = self.df
        if df.empty or columna not in df.columns:
            return df
        
        return df.sort_values(by=columna, ascending=ascending)

    def get_price_range(self) -> Tuple[float, float]:
        """Obtener el rango de precios disponible."""
        df = self.df
        if df.empty or 'Precio' not in df.columns:
            return (0.0, 0.0)
        
        return (float(df['Precio'].min()), float(df['Precio'].max()))

    def get_year_range(self) -> Tuple[int, int]:
        """Obtener el rango de años disponible."""
        df = self.df
        if df.empty or 'Año' not in df.columns:
            return (2000, 2024)
        
        return (int(df['Año'].min()), int(df['Año'].max()))

    @staticmethod
    def _aplicar_filtro_a_df(df: pd.DataFrame, atributo: str, operador: str, valor: Any) -> pd.DataFrame:
        """Método estático para aplicar un filtro a un DataFrame específico."""
        if df.empty or atributo not in df.columns:
            return df
        
        try:
            if operador == "==":
                return df[df[atributo] == valor]
            elif operador == "!=":
                return df[df[atributo] != valor]
            elif operador in (">", "<", ">=", "<="):
                return df.query(f"`{atributo}` {operador} @valor")
            elif operador == "contains":
                return df[df[atributo].astype(str).str.contains(str(valor), case=False, na=False)]
        except Exception as e:
            print(f"Error al aplicar filtro {atributo} {operador} {valor}: {e}")
        
        return df

    def export_filtered_data(self, df_filtrado: pd.DataFrame, ruta_salida: str):
        """
        Exportar datos filtrados a un nuevo archivo CSV.
        
        Args:
            df_filtrado: DataFrame con los datos filtrados
            ruta_salida: Ruta donde guardar el archivo exportado
        """
        try:
            df_filtrado.to_csv(ruta_salida, index=False)
            print(f"Datos exportados exitosamente a: {ruta_salida}")
        except Exception as e:
            print(f"Error al exportar datos: {e}")

    def get_summary_stats(self) -> dict:
        """Obtener estadísticas resumidas del dataset."""
        df = self.df
        if df.empty:
            return {}
        
        stats = {
            'total_registros': len(df),
            'columnas': list(df.columns),
        }
        
        # Estadísticas específicas para vehículos
        if 'Disponible' in df.columns:
            stats['disponibles'] = len(df[df['Disponible'] == True])
            stats['vendidos'] = len(df[df['Disponible'] == False])
        
        if 'Precio' in df.columns:
            stats['precio_promedio'] = df['Precio'].mean()
            stats['precio_min'] = df['Precio'].min()
            stats['precio_max'] = df['Precio'].max()
        
        if 'Marca' in df.columns:
            stats['marcas_disponibles'] = df['Marca'].nunique()
            stats['marca_mas_comun'] = df['Marca'].mode().iloc[0] if not df['Marca'].mode().empty else None
        
        return stats


class MultiTypeVehicleFilter:
    """Clase para filtrar múltiples tipos de vehículos simultáneamente."""
    
    def __init__(self, carpeta_csv: str = "."):
        """
        Inicializar filtro multi-tipo.
        
        Args:
            carpeta_csv: Directorio donde se encuentran los archivos CSV
        """
        self.carpeta_csv = carpeta_csv
        self.filters = {}
        
        # Inicializar filtros para cada tipo de vehículo
        for tipo in ['automoviles', 'motocicletas', 'camiones']:
            try:
                self.filters[tipo] = DataFilter(tipo, carpeta_csv)
            except Exception as e:
                print(f"Error al inicializar filtro para {tipo}: {e}")

    def search_all_types(self, termino: str) -> dict:
        """
        Buscar un término en todos los tipos de vehículos.
        
        Args:
            termino: Término de búsqueda
            
        Returns:
            Diccionario con resultados por tipo de vehículo
        """
        resultados = {}
        
        for tipo, filtro in self.filters.items():
            try:
                df_resultado = filtro.search_text(termino)
                if not df_resultado.empty:
                    resultados[tipo] = df_resultado
            except Exception as e:
                print(f"Error al buscar en {tipo}: {e}")
        
        return resultados

    def get_all_available_vehicles(self) -> dict:
        """Obtener todos los vehículos disponibles por tipo."""
        resultados = {}
        
        for tipo, filtro in self.filters.items():
            try:
                df_disponibles = filtro.get_available_vehicles()
                if not df_disponibles.empty:
                    resultados[tipo] = df_disponibles
            except Exception as e:
                print(f"Error al obtener vehículos disponibles de {tipo}: {e}")
        
        return resultados

    def get_combined_stats(self) -> dict:
        """Obtener estadísticas combinadas de todos los tipos."""
        stats_combinadas = {
            'total_vehiculos': 0,
            'total_disponibles': 0,
            'por_tipo': {}
        }
        
        for tipo, filtro in self.filters.items():
            try:
                stats_tipo = filtro.get_summary_stats()
                stats_combinadas['por_tipo'][tipo] = stats_tipo
                
                if 'total_registros' in stats_tipo:
                    stats_combinadas['total_vehiculos'] += stats_tipo['total_registros']
                
                if 'disponibles' in stats_tipo:
                    stats_combinadas['total_disponibles'] += stats_tipo['disponibles']
                    
            except Exception as e:
                print(f"Error al obtener estadísticas de {tipo}: {e}")
        
        return stats_combinadas

    def reload_all(self):
        """Recargar todos los filtros."""
        for filtro in self.filters.values():
            filtro.reload()