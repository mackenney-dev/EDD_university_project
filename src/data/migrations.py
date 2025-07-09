"""
Sistema de migración de CSV a Parquet para ChileAutos
"""

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os
import shutil
from datetime import datetime
from typing import Dict, List, Any, Optional
import logging

class DataMigration:
    """
    Sistema de migración de datos de CSV a Parquet.
    
    Este sistema maneja la migración completa de archivos CSV existentes
    a formato Parquet con optimizaciones de rendimiento y compresión.
    """
    
    def __init__(self, data_dir: str = "data"):
        """
        Inicializa el sistema de migración.
        
        Args:
            data_dir (str): Directorio de datos
        """
        self.data_dir = data_dir
        self.backup_dir = os.path.join(data_dir, "backup")
        self.parquet_dir = os.path.join(data_dir, "parquet")
        
        # Configurar logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Asegurar directorios
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Asegura que existan los directorios necesarios"""
        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.backup_dir, exist_ok=True)
        os.makedirs(self.parquet_dir, exist_ok=True)
    
    def migrar_csv_a_parquet(self, archivo_csv: str) -> bool:
        """
        Migra un archivo CSV específico a formato Parquet.
        
        Args:
            archivo_csv (str): Nombre del archivo CSV
            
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
                compression='snappy',
                row_group_size=10000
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
    
    def migrar_todos_los_csv(self) -> Dict[str, bool]:
        """
        Migra todos los archivos CSV del directorio de datos.
        
        Returns:
            Dict[str, bool]: Diccionario con el resultado de cada migración
        """
        resultados = {}
        
        # Lista de archivos CSV esperados
        archivos_csv = ['users.csv', 'vehicles.csv', 'transactions.csv']
        
        for archivo in archivos_csv:
            self.logger.info(f"Iniciando migración de {archivo}")
            resultados[archivo] = self.migrar_csv_a_parquet(archivo)
        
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
            df['año'] = pd.to_numeric(df['año'], errors='coerce').astype('Int64')
        
        if 'precio' in df.columns:
            df['precio'] = pd.to_numeric(df['precio'], errors='coerce').astype('float64')
        
        if 'kilometraje' in df.columns:
            df['kilometraje'] = pd.to_numeric(df['kilometraje'], errors='coerce').astype('Int64')
        
        # Convertir columnas específicas de automóviles
        if 'puertas' in df.columns:
            df['puertas'] = pd.to_numeric(df['puertas'], errors='coerce').astype('Int64')
        
        if 'cilindrada' in df.columns:
            df['cilindrada'] = pd.to_numeric(df['cilindrada'], errors='coerce').astype('Int64')
        
        if 'carga_kg' in df.columns:
            df['carga_kg'] = pd.to_numeric(df['carga_kg'], errors='coerce').astype('Int64')
        
        if 'ejes' in df.columns:
            df['ejes'] = pd.to_numeric(df['ejes'], errors='coerce').astype('Int64')
        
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
            df['balance'] = pd.to_numeric(df['balance'], errors='coerce').astype('float64')
        
        if 'salario' in df.columns:
            df['salario'] = pd.to_numeric(df['salario'], errors='coerce').astype('float64')
        
        if 'comision_total' in df.columns:
            df['comision_total'] = pd.to_numeric(df['comision_total'], errors='coerce').astype('float64')
        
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
        
        if 'fecha_nombramiento' in df.columns:
            df['fecha_nombramiento'] = pd.to_datetime(df['fecha_nombramiento'], errors='coerce')
        
        return df
    
    def _optimizar_transacciones(self, df: pd.DataFrame) -> pd.DataFrame:
        """Optimiza tipos de datos para archivo de transacciones"""
        # Convertir columnas numéricas
        if 'monto' in df.columns:
            df['monto'] = pd.to_numeric(df['monto'], errors='coerce').astype('float64')
        
        if 'comision' in df.columns:
            df['comision'] = pd.to_numeric(df['comision'], errors='coerce').astype('float64')
        
        # Convertir columnas de texto a categorías
        columnas_categoria = ['tipo', 'tipo_vehiculo']
        for col in columnas_categoria:
            if col in df.columns:
                df[col] = df[col].astype('category')
        
        # Convertir fechas
        if 'fecha' in df.columns:
            df['fecha'] = pd.to_datetime(df['fecha'], errors='coerce')
        
        return df
    
    def _optimizar_general(self, df: pd.DataFrame) -> pd.DataFrame:
        """Aplicar optimizaciones generales"""
        # Convertir columnas de texto largas a string
        columnas_string = ['nombre', 'apellido', 'email', 'direccion']
        for col in columnas_string:
            if col in df.columns:
                df[col] = df[col].astype('string')
        
        # Convertir columnas de texto cortas a categorías
        columnas_categoria_corta = ['telefono', 'id_persona', 'id_vehiculo', 'id_transaccion']
        for col in columnas_categoria_corta:
            if col in df.columns:
                df[col] = df[col].astype('category')
        
        return df
    
    def _crear_backup(self, ruta_original: str, nombre_archivo: str):
        """Crea un backup del archivo original"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_backup = f"{os.path.splitext(nombre_archivo)[0]}_{timestamp}.csv"
        ruta_backup = os.path.join(self.backup_dir, nombre_backup)
        
        shutil.copy2(ruta_original, ruta_backup)
        self.logger.info(f"Backup creado: {ruta_backup}")
    
    def _verificar_integridad(self, ruta_csv: str, ruta_parquet: str) -> bool:
        """
        Verifica la integridad de la migración comparando datos.
        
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
            
            # Verificar datos (comparar primeras y últimas filas)
            for col in df_csv.columns:
                if df_csv[col].dtype != df_parquet[col].dtype:
                    # Para columnas con tipos diferentes, comparar valores
                    if not df_csv[col].equals(df_parquet[col]):
                        self.logger.error(f"Diferencia en columna: {col}")
                        return False
            
            self.logger.info("Verificación de integridad exitosa")
            return True
            
        except Exception as e:
            self.logger.error(f"Error en verificación de integridad: {str(e)}")
            return False
    
    def leer_parquet(self, nombre_archivo: str) -> Optional[pd.DataFrame]:
        """
        Lee un archivo Parquet.
        
        Args:
            nombre_archivo (str): Nombre del archivo (sin extensión)
            
        Returns:
            Optional[pd.DataFrame]: DataFrame leído o None si hay error
        """
        try:
            ruta_parquet = os.path.join(self.parquet_dir, f"{nombre_archivo}.parquet")
            
            if not os.path.exists(ruta_parquet):
                self.logger.warning(f"Archivo Parquet no encontrado: {ruta_parquet}")
                return None
            
            self.logger.info(f"Leyendo Parquet: {ruta_parquet}")
            df = pd.read_parquet(ruta_parquet)
            
            return df
            
        except Exception as e:
            self.logger.error(f"Error leyendo Parquet {nombre_archivo}: {str(e)}")
            return None
    
    def escribir_parquet(self, df: pd.DataFrame, nombre_archivo: str, 
                        compression: str = 'snappy') -> bool:
        """
        Escribe un DataFrame a formato Parquet.
        
        Args:
            df (pd.DataFrame): DataFrame a escribir
            nombre_archivo (str): Nombre del archivo (sin extensión)
            compression (str): Tipo de compresión
            
        Returns:
            bool: True si la escritura fue exitosa
        """
        try:
            ruta_parquet = os.path.join(self.parquet_dir, f"{nombre_archivo}.parquet")
            
            # Optimizar tipos de datos antes de escribir
            df_optimizado = self._optimizar_tipos_datos(df, nombre_archivo)
            
            # Convertir a PyArrow Table
            tabla = pa.Table.from_pandas(df_optimizado)
            
            # Escribir con compresión
            pq.write_table(
                tabla,
                ruta_parquet,
                compression=compression,
                row_group_size=10000
            )
            
            self.logger.info(f"Parquet escrito exitosamente: {ruta_parquet}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error escribiendo Parquet {nombre_archivo}: {str(e)}")
            return False
    
    def obtener_estadisticas_archivo(self, nombre_archivo: str) -> Dict[str, Any]:
        """
        Obtiene estadísticas de un archivo Parquet.
        
        Args:
            nombre_archivo (str): Nombre del archivo (sin extensión)
            
        Returns:
            Dict[str, Any]: Estadísticas del archivo
        """
        try:
            ruta_parquet = os.path.join(self.parquet_dir, f"{nombre_archivo}.parquet")
            
            if not os.path.exists(ruta_parquet):
                return {"error": "Archivo no encontrado"}
            
            # Leer metadatos
            metadata = pq.read_metadata(ruta_parquet)
            
            # Obtener estadísticas del archivo
            stats = os.stat(ruta_parquet)
            
            return {
                "nombre_archivo": f"{nombre_archivo}.parquet",
                "tamaño_bytes": stats.st_size,
                "tamaño_mb": round(stats.st_size / (1024 * 1024), 2),
                "num_filas": metadata.num_rows,
                "num_columnas": metadata.num_columns,
                "compresion": metadata.compression,
                "fecha_modificacion": datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
            }
            
        except Exception as e:
            return {"error": str(e)}
    
    def obtener_estadisticas_todos(self) -> Dict[str, Dict[str, Any]]:
        """
        Obtiene estadísticas de todos los archivos Parquet.
        
        Returns:
            Dict[str, Dict[str, Any]]: Estadísticas de todos los archivos
        """
        estadisticas = {}
        
        archivos_esperados = ['users', 'vehicles', 'transactions']
        
        for archivo in archivos_esperados:
            estadisticas[archivo] = self.obtener_estadisticas_archivo(archivo)
        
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
            self.logger.error(f"Error limpiando backups: {str(e)}")
    
    def verificar_migracion_completa(self) -> Dict[str, bool]:
        """
        Verifica si la migración está completa.
        
        Returns:
            Dict[str, bool]: Estado de migración de cada archivo
        """
        estado_migracion = {}
        
        archivos_esperados = ['users', 'vehicles', 'transactions']
        
        for archivo in archivos_esperados:
            ruta_csv = os.path.join(self.data_dir, f"{archivo}.csv")
            ruta_parquet = os.path.join(self.parquet_dir, f"{archivo}.parquet")
            
            csv_existe = os.path.exists(ruta_csv)
            parquet_existe = os.path.exists(ruta_parquet)
            
            estado_migracion[archivo] = {
                'csv_existe': csv_existe,
                'parquet_existe': parquet_existe,
                'migrado': parquet_existe
            }
        
        return estado_migracion 