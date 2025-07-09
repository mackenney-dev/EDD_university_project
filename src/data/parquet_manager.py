"""
Gestor de datos Parquet para ChileAutos
"""

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os
import shutil
from typing import Dict, List, Any, Optional, Union
from datetime import datetime
import logging
import time

class ParquetManager:
    """
    Gestor especializado para datos en formato Parquet.
    
    Este módulo proporciona:
    - Conversión automática de CSV a Parquet
    - Optimización de tipos de datos
    - Compresión y rendimiento mejorado
    - Validación de integridad
    - Estadísticas de archivos
    """
    
    def __init__(self, data_dir: str = "data"):
        """
        Inicializa el gestor de Parquet.
        
        Args:
            data_dir (str): Directorio de datos
        """
        self.data_dir = data_dir
        self.parquet_dir = os.path.join(data_dir, "parquet")
        self.backup_dir = os.path.join(data_dir, "backup")
        
        # Configurar logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Asegura que existan los directorios necesarios"""
        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.parquet_dir, exist_ok=True)
        os.makedirs(self.backup_dir, exist_ok=True)
    
    def migrar_csv_a_parquet(self, archivo_csv: str, 
                            compression: str = 'snappy',
                            row_group_size: int = 10000) -> bool:
        """
        Migra un archivo CSV específico a formato Parquet.
        
        Args:
            archivo_csv (str): Nombre del archivo CSV
            compression (str): Tipo de compresión ('snappy', 'gzip', 'brotli')
            row_group_size (int): Tamaño del grupo de filas
            
        Returns:
            bool: True si la migración fue exitosa
        """
        try:
            ruta_csv = os.path.join(self.data_dir, archivo_csv)
            nombre_base = os.path.splitext(archivo_csv)[0]
            ruta_parquet = os.path.join(self.parquet_dir, f"{nombre_base}.parquet")
            
            if not os.path.exists(ruta_csv):
                self.logger.warning(f"Archivo CSV no encontrado: {ruta_csv}")
                return False
            
            # Crear backup del CSV original
            self._crear_backup(ruta_csv, archivo_csv)
            
            # Leer CSV
            self.logger.info(f"Leyendo CSV: {ruta_csv}")
            df = pd.read_csv(ruta_csv)
            
            # Optimizar tipos de datos
            df_optimizado = self._optimizar_tipos_datos(df, nombre_base)
            
            # Convertir a PyArrow Table
            tabla = pa.Table.from_pandas(df_optimizado)
            
            # Escribir Parquet con compresión
            self.logger.info(f"Escribiendo Parquet: {ruta_parquet}")
            pq.write_table(
                tabla, 
                ruta_parquet,
                compression=compression,
                row_group_size=row_group_size
            )
            
            # Verificar integridad
            if self._verificar_integridad(ruta_csv, ruta_parquet):
                self.logger.info(f"Migración exitosa: {archivo_csv} -> {nombre_base}.parquet")
                return True
            else:
                self.logger.error(f"Error de integridad en migración: {archivo_csv}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error en migración de {archivo_csv}: {str(e)}")
            return False
    
    def migrar_todos_los_csv(self, compression: str = 'snappy') -> Dict[str, bool]:
        """
        Migra todos los archivos CSV del directorio de datos.
        
        Args:
            compression (str): Tipo de compresión a usar
            
        Returns:
            Dict[str, bool]: Diccionario con el resultado de cada migración
        """
        resultados = {}
        
        # Lista de archivos CSV esperados
        archivos_csv = ['users.csv', 'vehicles.csv', 'transactions.csv']
        
        for archivo in archivos_csv:
            self.logger.info(f"Iniciando migración de {archivo}")
            resultados[archivo] = self.migrar_csv_a_parquet(archivo, compression)
        
        return resultados
    
    def _optimizar_tipos_datos(self, df: pd.DataFrame, nombre_archivo: str) -> pd.DataFrame:
        """
        Optimiza los tipos de datos para mejor rendimiento en Parquet.
        
        Args:
            df (pd.DataFrame): DataFrame original
            nombre_archivo (str): Nombre del archivo para aplicar optimizaciones específicas
            
        Returns:
            pd.DataFrame: DataFrame optimizado
        """
        df_optimizado = df.copy()
        
        # Optimizaciones específicas por tipo de archivo
        if nombre_archivo == 'vehicles':
            df_optimizado = self._optimizar_vehiculos(df_optimizado)
        elif nombre_archivo == 'users':
            df_optimizado = self._optimizar_usuarios(df_optimizado)
        elif nombre_archivo == 'transactions':
            df_optimizado = self._optimizar_transacciones(df_optimizado)
        
        # Optimizaciones generales
        df_optimizado = self._optimizar_general(df_optimizado)
        
        return df_optimizado
    
    def _optimizar_vehiculos(self, df: pd.DataFrame) -> pd.DataFrame:
        """Optimiza tipos de datos para archivo de vehículos"""
        # Convertir columnas numéricas
        if 'año' in df.columns:
            df['año'] = pd.to_numeric(df['año'], errors='coerce')
        
        if 'precio' in df.columns:
            df['precio'] = pd.to_numeric(df['precio'], errors='coerce')
        
        if 'kilometraje' in df.columns:
            df['kilometraje'] = pd.to_numeric(df['kilometraje'], errors='coerce')
        
        # Convertir columnas específicas de automóviles
        if 'puertas' in df.columns:
            df['puertas'] = pd.to_numeric(df['puertas'], errors='coerce')
        
        if 'cilindrada' in df.columns:
            df['cilindrada'] = pd.to_numeric(df['cilindrada'], errors='coerce')
        
        if 'carga_kg' in df.columns:
            df['carga_kg'] = pd.to_numeric(df['carga_kg'], errors='coerce')
        
        if 'ejes' in df.columns:
            df['ejes'] = pd.to_numeric(df['ejes'], errors='coerce')
        
        # Convertir columnas de texto a categorías
        columnas_categoria = ['marca', 'modelo', 'color', 'tipo_vehiculo', 'estado']
        for col in columnas_categoria:
            if col in df.columns:
                df[col] = df[col].astype('category')
        
        return df
    
    def _optimizar_usuarios(self, df: pd.DataFrame) -> pd.DataFrame:
        """Optimiza tipos de datos para archivo de usuarios"""
        # Convertir columnas numéricas
        if 'balance' in df.columns:
            df['balance'] = pd.to_numeric(df['balance'], errors='coerce')
        
        if 'salario' in df.columns:
            df['salario'] = pd.to_numeric(df['salario'], errors='coerce')
        
        if 'comision_total' in df.columns:
            df['comision_total'] = pd.to_numeric(df['comision_total'], errors='coerce')
        
        # Convertir columnas de texto a categorías
        columnas_categoria = ['tipo_usuario', 'cargo', 'nivel_acceso']
        for col in columnas_categoria:
            if col in df.columns:
                df[col] = df[col].astype('category')
        
        # Convertir fechas
        if 'fecha_registro' in df.columns:
            df['fecha_registro'] = pd.to_datetime(df['fecha_registro'], errors='coerce')
        
        if 'fecha_contratacion' in df.columns:
            df['fecha_contratacion'] = pd.to_datetime(df['fecha_contratacion'], errors='coerce')
        
        return df
    
    def _optimizar_transacciones(self, df: pd.DataFrame) -> pd.DataFrame:
        """Optimiza tipos de datos para archivo de transacciones"""
        # Convertir columnas numéricas
        if 'monto' in df.columns:
            df['monto'] = pd.to_numeric(df['monto'], errors='coerce')
        
        if 'comision' in df.columns:
            df['comision'] = pd.to_numeric(df['comision'], errors='coerce')
        
        # Convertir fechas
        if 'fecha' in df.columns:
            df['fecha'] = pd.to_datetime(df['fecha'], errors='coerce')
        
        # Convertir columnas de texto a categorías
        columnas_categoria = ['tipo_transaccion', 'estado']
        for col in columnas_categoria:
            if col in df.columns:
                df[col] = df[col].astype('category')
        
        return df
    
    def _optimizar_general(self, df: pd.DataFrame) -> pd.DataFrame:
        """Optimizaciones generales para todos los DataFrames"""
        # Eliminar filas completamente vacías
        df = df.dropna(how='all')
        
        # Rellenar valores NaN apropiadamente
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].fillna('')
            elif df[col].dtype in ['int64', 'float64']:
                df[col] = df[col].fillna(0)
        
        return df
    
    def _crear_backup(self, ruta_original: str, nombre_archivo: str):
        """Crea un backup del archivo original"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_backup = f"{nombre_archivo}.backup_{timestamp}"
        ruta_backup = os.path.join(self.backup_dir, nombre_backup)
        
        try:
            shutil.copy2(ruta_original, ruta_backup)
            self.logger.info(f"Backup creado: {ruta_backup}")
        except Exception as e:
            self.logger.warning(f"No se pudo crear backup: {e}")
    
    def _verificar_integridad(self, ruta_csv: str, ruta_parquet: str) -> bool:
        """
        Verifica la integridad de la migración comparando CSV y Parquet.
        
        Args:
            ruta_csv (str): Ruta del archivo CSV original
            ruta_parquet (str): Ruta del archivo Parquet generado
            
        Returns:
            bool: True si la integridad es correcta
        """
        try:
            # Leer ambos archivos
            df_csv = pd.read_csv(ruta_csv)
            df_parquet = pd.read_parquet(ruta_parquet)
            
            # Verificar número de filas
            if len(df_csv) != len(df_parquet):
                self.logger.error(f"Diferencia en número de filas: CSV={len(df_csv)}, Parquet={len(df_parquet)}")
                return False
            
            # Verificar columnas
            if set(df_csv.columns) != set(df_parquet.columns):
                self.logger.error("Diferencia en columnas entre CSV y Parquet")
                return False
            
            # Verificar datos (primeras 5 filas)
            for col in df_csv.columns:
                if col in df_parquet.columns:
                    # Comparar valores (ignorando tipos de datos)
                    valores_csv = df_csv[col].astype(str).head()
                    valores_parquet = df_parquet[col].astype(str).head()
                    
                    if not valores_csv.equals(valores_parquet):
                        self.logger.warning(f"Diferencia en columna {col}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Error en verificación de integridad: {e}")
            return False
    
    def leer_parquet(self, nombre_archivo: str) -> Optional[pd.DataFrame]:
        """
        Lee un archivo Parquet.
        
        Args:
            nombre_archivo (str): Nombre del archivo Parquet
            
        Returns:
            Optional[pd.DataFrame]: DataFrame con los datos o None si hay error
        """
        ruta_parquet = os.path.join(self.parquet_dir, nombre_archivo)
        
        if not os.path.exists(ruta_parquet):
            self.logger.warning(f"Archivo Parquet no encontrado: {ruta_parquet}")
            return None
        
        try:
            df = pd.read_parquet(ruta_parquet)
            self.logger.info(f"Archivo Parquet leído exitosamente: {nombre_archivo}")
            return df
        except Exception as e:
            self.logger.error(f"Error leyendo Parquet {nombre_archivo}: {e}")
            return None
    
    def escribir_parquet(self, df: pd.DataFrame, nombre_archivo: str, 
                        compression: str = 'snappy') -> bool:
        """
        Escribe un DataFrame a formato Parquet.
        
        Args:
            df (pd.DataFrame): DataFrame a escribir
            nombre_archivo (str): Nombre del archivo
            compression (str): Tipo de compresión
            
        Returns:
            bool: True si la escritura fue exitosa
        """
        ruta_parquet = os.path.join(self.parquet_dir, nombre_archivo)
        
        try:
            df.to_parquet(ruta_parquet, compression=compression, index=False)
            self.logger.info(f"Archivo Parquet escrito exitosamente: {nombre_archivo}")
            return True
        except Exception as e:
            self.logger.error(f"Error escribiendo Parquet {nombre_archivo}: {e}")
            return False
    
    def obtener_estadisticas_archivo(self, nombre_archivo: str) -> Dict[str, Any]:
        """
        Obtiene estadísticas de un archivo Parquet.
        
        Args:
            nombre_archivo (str): Nombre del archivo
            
        Returns:
            Dict[str, Any]: Estadísticas del archivo
        """
        ruta_parquet = os.path.join(self.parquet_dir, nombre_archivo)
        
        if not os.path.exists(ruta_parquet):
            return {}
        
        try:
            # Obtener información del archivo
            file_size = os.path.getsize(ruta_parquet)
            
            # Leer metadata
            metadata = pq.read_metadata(ruta_parquet)
            
            # Leer datos para estadísticas
            df = pd.read_parquet(ruta_parquet)
            
            return {
                'nombre_archivo': nombre_archivo,
                'tamaño_bytes': file_size,
                'tamaño_mb': file_size / (1024 * 1024),
                'num_filas': len(df),
                'num_columnas': len(df.columns),
                'columnas': list(df.columns),
                'tipos_datos': df.dtypes.to_dict(),
                'compression': metadata.compression,
                'num_row_groups': metadata.num_row_groups,
                'fecha_modificacion': datetime.fromtimestamp(os.path.getmtime(ruta_parquet))
            }
            
        except Exception as e:
            self.logger.error(f"Error obteniendo estadísticas de {nombre_archivo}: {e}")
            return {}
    
    def obtener_estadisticas_todos(self) -> Dict[str, Dict[str, Any]]:
        """
        Obtiene estadísticas de todos los archivos Parquet.
        
        Returns:
            Dict[str, Dict[str, Any]]: Estadísticas de todos los archivos
        """
        estadisticas = {}
        
        archivos_parquet = ['users.parquet', 'vehicles.parquet', 'transactions.parquet']
        
        for archivo in archivos_parquet:
            stats = self.obtener_estadisticas_archivo(archivo)
            if stats:
                estadisticas[archivo] = stats
        
        return estadisticas
    
    def limpiar_backups_antiguos(self, dias_antiguedad: int = 30):
        """
        Limpia backups antiguos.
        
        Args:
            dias_antiguedad (int): Número de días para considerar un backup como antiguo
        """
        try:
            from datetime import timedelta
            
            fecha_limite = datetime.now() - timedelta(days=dias_antiguedad)
            
            for archivo in os.listdir(self.backup_dir):
                ruta_archivo = os.path.join(self.backup_dir, archivo)
                if os.path.isfile(ruta_archivo):
                    fecha_modificacion = datetime.fromtimestamp(os.path.getmtime(ruta_archivo))
                    if fecha_modificacion < fecha_limite:
                        os.remove(ruta_archivo)
                        self.logger.info(f"Backup eliminado: {archivo}")
                        
        except Exception as e:
            self.logger.error(f"Error limpiando backups: {e}")
    
    def verificar_migracion_completa(self) -> Dict[str, bool]:
        """
        Verifica si la migración a Parquet está completa.
        
        Returns:
            Dict[str, bool]: Estado de migración por archivo
        """
        estado_migracion = {}
        
        archivos_esperados = ['users.parquet', 'vehicles.parquet', 'transactions.parquet']
        
        for archivo in archivos_esperados:
            ruta_parquet = os.path.join(self.parquet_dir, archivo)
            estado_migracion[archivo] = os.path.exists(ruta_parquet)
        
        return estado_migracion
    
    def comparar_rendimiento_csv_vs_parquet(self, nombre_archivo: str) -> Dict[str, Any]:
        """
        Compara el rendimiento de lectura entre CSV y Parquet.
        
        Args:
            nombre_archivo (str): Nombre base del archivo (sin extensión)
            
        Returns:
            Dict[str, Any]: Resultados de la comparación
        """
        ruta_csv = os.path.join(self.data_dir, f"{nombre_archivo}.csv")
        ruta_parquet = os.path.join(self.parquet_dir, f"{nombre_archivo}.parquet")
        
        resultados = {
            'archivo': nombre_archivo,
            'csv_existe': os.path.exists(ruta_csv),
            'parquet_existe': os.path.exists(ruta_parquet),
            'tiempo_csv': 0.0,
            'tiempo_parquet': 0.0,
            'mejora_rendimiento': 0.0
        }
        
        if not resultados['csv_existe'] or not resultados['parquet_existe']:
            return resultados
        
        try:
            # Medir tiempo de lectura CSV
            start_time = time.time()
            df_csv = pd.read_csv(ruta_csv)
            tiempo_csv = time.time() - start_time
            resultados['tiempo_csv'] = tiempo_csv
            
            # Medir tiempo de lectura Parquet
            start_time = time.time()
            df_parquet = pd.read_parquet(ruta_parquet)
            tiempo_parquet = time.time() - start_time
            resultados['tiempo_parquet'] = tiempo_parquet
            
            # Calcular mejora
            if tiempo_csv > 0:
                resultados['mejora_rendimiento'] = (tiempo_csv - tiempo_parquet) / tiempo_csv * 100
            
            # Verificar consistencia
            resultados['consistente'] = len(df_csv) == len(df_parquet)
            
        except Exception as e:
            self.logger.error(f"Error comparando rendimiento: {e}")
        
        return resultados 