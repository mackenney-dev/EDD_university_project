"""
Gestor de datos modular para manejar archivos CSV y Parquet
"""

import csv
import os
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from typing import List, Dict, Any, Optional, Union
from datetime import datetime
import logging

from models.concesionaria import Concesionaria
from models.persona import Cliente, Empleado, Administrador
from models.vehiculo import Vehiculo, Automovil, Motocicleta, Camion
from models.transaccion import Transaccion

class DataManager:
    """
    Gestor de datos modular para manejar archivos CSV y Parquet.
    
    Este gestor implementa:
    - Soporte dual para CSV y Parquet
    - Migración automática entre formatos
    - Optimización de tipos de datos
    - Manejo robusto de errores
    - Logging detallado
    """
    
    def __init__(self, use_parquet: bool = True):
        """
        Inicializa el gestor de datos.
        
        Args:
            use_parquet (bool): Si usar formato Parquet (True) o CSV (False)
        """
        self.concesionaria = Concesionaria()
        self.data_dir = "data"
        self.parquet_dir = os.path.join(self.data_dir, "parquet")
        self.use_parquet = use_parquet
        
        # Configurar logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        self.ensure_data_directory()
    
    def ensure_data_directory(self):
        """Asegura que existe el directorio de datos"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        if self.use_parquet and not os.path.exists(self.parquet_dir):
            os.makedirs(self.parquet_dir)
    
    def initialize_data(self):
        """Inicializa los datos con información de ejemplo si no existen"""
        self.load_all_data()
        
        # Si no hay empleados o administradores, crear datos de ejemplo completos
        if not self.concesionaria.empleados or not self.concesionaria.administradores:
            self.logger.info("Creando datos de ejemplo completos...")
            self.create_sample_data()
            self.save_all_data()
    
    def create_sample_data(self):
        """Crea datos de ejemplo para la aplicación"""
        # Crear clientes
        clientes_ejemplo = [
            Cliente("1001", "Juan", "Pérez", "juan.perez@email.com", "+56912345678", "Av. Providencia 123"),
            Cliente("1002", "María", "González", "maria.gonzalez@email.com", "+56987654321", "Av. Las Condes 456"),
            Cliente("1003", "Carlos", "Rodríguez", "carlos.rodriguez@email.com", "+56911223344", "Av. Vitacura 789")
        ]
        
        for cliente in clientes_ejemplo:
            self.concesionaria.agregar_cliente(cliente)
        
        # Crear empleados
        empleados_ejemplo = [
            Empleado("2001", "Ana", "Martínez", "ana.martinez@chileautos.cl", "+56999887766", "Vendedor Senior"),
            Empleado("2002", "Luis", "Fernández", "luis.fernandez@chileautos.cl", "+56988776655", "Vendedor"),
            Empleado("2003", "Patricia", "Silva", "patricia.silva@chileautos.cl", "+56977665544", "Vendedor")
        ]
        
        for empleado in empleados_ejemplo:
            self.concesionaria.agregar_empleado(empleado)
        
        # Crear administradores
        admin_ejemplo = Administrador("3001", "Roberto", "Mendoza", "roberto.mendoza@chileautos.cl", "+56966554433", "completo")
        self.concesionaria.agregar_administrador(admin_ejemplo)
        
        # Crear vehículos
        vehiculos_ejemplo = [
            Automovil("V001", "Toyota", "Corolla", 2022, "Blanco", 25000000, 4, "gasolina"),
            Automovil("V002", "Honda", "Civic", 2021, "Negro", 22000000, 4, "gasolina"),
            Automovil("V003", "Nissan", "Sentra", 2023, "Gris", 23000000, 4, "gasolina"),
            Automovil("V004", "Ford", "Focus", 2022, "Azul", 20000000, 5, "gasolina"),
            Automovil("V005", "Chevrolet", "Cruze", 2021, "Rojo", 21000000, 4, "diesel"),
            Motocicleta("V006", "Yamaha", "YZF-R3", 2022, "Azul", 8000000, 321),
            Motocicleta("V007", "Honda", "CBR 600RR", 2021, "Rojo", 12000000, 599),
            Motocicleta("V008", "Kawasaki", "Ninja 400", 2023, "Verde", 9000000, 399),
            Motocicleta("V009", "Suzuki", "GSX-R750", 2022, "Negro", 15000000, 750),
            Camion("V010", "Volvo", "FH16", 2020, "Blanco", 45000000, 20000, 3),
            Camion("V011", "Scania", "R500", 2021, "Azul", 52000000, 25000, 3),
            Camion("V012", "Mercedes", "Actros", 2022, "Gris", 48000000, 22000, 2),
            Camion("V013", "MAN", "TGX", 2021, "Negro", 50000000, 24000, 3)
        ]
        
        for vehiculo in vehiculos_ejemplo:
            self.concesionaria.agregar_vehiculo(vehiculo)
    
    def load_all_data(self):
        """Carga todos los datos desde archivos CSV o Parquet"""
        self.load_users()
        self.load_vehicles()
        self.load_transactions()
    
    def save_all_data(self):
        """Guarda todos los datos en archivos CSV o Parquet"""
        self.save_users()
        self.save_vehicles()
        self.save_transactions()
    
    def load_users(self):
        """Carga usuarios desde CSV o Parquet"""
        if self.use_parquet:
            self._load_users_parquet()
        else:
            self._load_users_csv()
    
    def _load_users_csv(self):
        """Carga usuarios desde CSV"""
        file_path = os.path.join(self.data_dir, "users.csv")
        if not os.path.exists(file_path):
            return
        
        try:
            with open(file_path, 'r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        usuario = Cliente.from_dict(row) if row['tipo_usuario'] == 'cliente' else \
                                Empleado.from_dict(row) if row['tipo_usuario'] == 'empleado' else \
                                Administrador.from_dict(row)
                        
                        if isinstance(usuario, Cliente):
                            self.concesionaria.agregar_cliente(usuario)
                        elif isinstance(usuario, Empleado):
                            self.concesionaria.agregar_empleado(usuario)
                        elif isinstance(usuario, Administrador):
                            self.concesionaria.agregar_administrador(usuario)
                    except Exception as e:
                        self.logger.error(f"Error cargando usuario {row.get('id_persona', 'unknown')}: {e}")
        except Exception as e:
            self.logger.error(f"Error cargando archivo de usuarios: {e}")
    
    def _load_users_parquet(self):
        """Carga usuarios desde Parquet"""
        file_path = os.path.join(self.parquet_dir, "users.parquet")
        if not os.path.exists(file_path):
            return
        
        try:
            df = pd.read_parquet(file_path)
            for _, row in df.iterrows():
                try:
                    # Convertir Series a dict
                    row_dict = row.to_dict()
                    usuario = Cliente.from_dict(row_dict) if row_dict['tipo_usuario'] == 'cliente' else \
                            Empleado.from_dict(row_dict) if row_dict['tipo_usuario'] == 'empleado' else \
                            Administrador.from_dict(row_dict)
                    
                    if isinstance(usuario, Cliente):
                        self.concesionaria.agregar_cliente(usuario)
                    elif isinstance(usuario, Empleado):
                        self.concesionaria.agregar_empleado(usuario)
                    elif isinstance(usuario, Administrador):
                        self.concesionaria.agregar_administrador(usuario)
                except Exception as e:
                    self.logger.error(f"Error cargando usuario {row.get('id_persona', 'unknown')}: {e}")
        except Exception as e:
            self.logger.error(f"Error cargando archivo de usuarios: {e}")
    
    def save_users(self):
        """Guarda usuarios en CSV o Parquet"""
        if self.use_parquet:
            self._save_users_parquet()
        else:
            self._save_users_csv()
    
    def _save_users_csv(self):
        """Guarda usuarios en CSV"""
        file_path = os.path.join(self.data_dir, "users.csv")
        
        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as file:
                # Obtener todos los usuarios
                usuarios = []
                usuarios.extend(self.concesionaria.clientes.values())
                usuarios.extend(self.concesionaria.empleados.values())
                usuarios.extend(self.concesionaria.administradores.values())
                
                if not usuarios:
                    return
                
                # Obtener todos los campos posibles
                all_fields = set()
                for usuario in usuarios:
                    all_fields.update(usuario.to_dict().keys())
                
                # Escribir encabezados
                fieldnames = list(all_fields)
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                
                # Escribir datos
                for usuario in usuarios:
                    user_dict = usuario.to_dict()
                    # Asegurar que todos los campos estén presentes
                    for field in fieldnames:
                        if field not in user_dict:
                            user_dict[field] = ''
                    writer.writerow(user_dict)
        except Exception as e:
            self.logger.error(f"Error guardando archivo de usuarios: {e}")
    
    def _save_users_parquet(self):
        """Guarda usuarios en Parquet"""
        file_path = os.path.join(self.parquet_dir, "users.parquet")
        
        try:
            # Obtener todos los usuarios
            usuarios = []
            usuarios.extend(self.concesionaria.clientes.values())
            usuarios.extend(self.concesionaria.empleados.values())
            usuarios.extend(self.concesionaria.administradores.values())
            
            if not usuarios:
                return
            
            # Convertir a DataFrame
            data = []
            for usuario in usuarios:
                data.append(usuario.to_dict())
            
            df = pd.DataFrame(data)
            
            # Optimizar tipos de datos
            df = self._optimizar_tipos_usuarios(df)
            
            # Escribir Parquet
            df.to_parquet(file_path, compression='snappy', index=False)
            
        except Exception as e:
            self.logger.error(f"Error guardando archivo de usuarios: {e}")
    
    def load_vehicles(self):
        """Carga vehículos desde CSV o Parquet"""
        if self.use_parquet:
            self._load_vehicles_parquet()
        else:
            self._load_vehicles_csv()
    
    def _load_vehicles_csv(self):
        """Carga vehículos desde CSV"""
        file_path = os.path.join(self.data_dir, "vehicles.csv")
        if not os.path.exists(file_path):
            return
        
        try:
            with open(file_path, 'r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        vehiculo = Vehiculo.from_dict(row)
                        self.concesionaria.agregar_vehiculo(vehiculo)
                    except Exception as e:
                        self.logger.error(f"Error cargando vehículo {row.get('id_vehiculo', 'unknown')}: {e}")
        except Exception as e:
            self.logger.error(f"Error cargando archivo de vehículos: {e}")
    
    def _load_vehicles_parquet(self):
        """Carga vehículos desde Parquet"""
        file_path = os.path.join(self.parquet_dir, "vehicles.parquet")
        if not os.path.exists(file_path):
            return
        
        try:
            df = pd.read_parquet(file_path)
            for _, row in df.iterrows():
                try:
                    # Convertir Series a dict
                    row_dict = row.to_dict()
                    vehiculo = Vehiculo.from_dict(row_dict)
                    self.concesionaria.agregar_vehiculo(vehiculo)
                except Exception as e:
                    self.logger.error(f"Error cargando vehículo {row.get('id_vehiculo', 'unknown')}: {e}")
        except Exception as e:
            self.logger.error(f"Error cargando archivo de vehículos: {e}")
    
    def save_vehicles(self):
        """Guarda vehículos en CSV o Parquet"""
        if self.use_parquet:
            self._save_vehicles_parquet()
        else:
            self._save_vehicles_csv()
    
    def _save_vehicles_csv(self):
        """Guarda vehículos en CSV"""
        file_path = os.path.join(self.data_dir, "vehicles.csv")
        
        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as file:
                vehiculos = list(self.concesionaria.vehiculos.values())
                
                if not vehiculos:
                    return
                
                # Obtener todos los campos posibles
                all_fields = set()
                for vehiculo in vehiculos:
                    all_fields.update(vehiculo.to_dict().keys())
                
                # Escribir encabezados
                fieldnames = list(all_fields)
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                
                # Escribir datos
                for vehiculo in vehiculos:
                    vehiculo_dict = vehiculo.to_dict()
                    # Asegurar que todos los campos estén presentes
                    for field in fieldnames:
                        if field not in vehiculo_dict:
                            vehiculo_dict[field] = ''
                    writer.writerow(vehiculo_dict)
        except Exception as e:
            self.logger.error(f"Error guardando archivo de vehículos: {e}")
    
    def _save_vehicles_parquet(self):
        """Guarda vehículos en Parquet"""
        file_path = os.path.join(self.parquet_dir, "vehicles.parquet")
        
        try:
            vehiculos = list(self.concesionaria.vehiculos.values())
            
            if not vehiculos:
                return
            
            # Convertir a DataFrame
            data = []
            for vehiculo in vehiculos:
                data.append(vehiculo.to_dict())
            
            df = pd.DataFrame(data)
            
            # Optimizar tipos de datos
            df = self._optimizar_tipos_vehiculos(df)
            
            # Escribir Parquet
            df.to_parquet(file_path, compression='snappy', index=False)
            
        except Exception as e:
            self.logger.error(f"Error guardando archivo de vehículos: {e}")
    
    def load_transactions(self):
        """Carga transacciones desde CSV o Parquet"""
        if self.use_parquet:
            self._load_transactions_parquet()
        else:
            self._load_transactions_csv()
    
    def _load_transactions_csv(self):
        """Carga transacciones desde CSV"""
        file_path = os.path.join(self.data_dir, "transactions.csv")
        if not os.path.exists(file_path):
            return
        
        try:
            with open(file_path, 'r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        transaccion = Transaccion.from_dict(row)
                        self.concesionaria.agregar_transaccion(transaccion)
                    except Exception as e:
                        self.logger.error(f"Error cargando transacción {row.get('id_transaccion', 'unknown')}: {e}")
        except Exception as e:
            self.logger.error(f"Error cargando archivo de transacciones: {e}")
    
    def _load_transactions_parquet(self):
        """Carga transacciones desde Parquet"""
        file_path = os.path.join(self.parquet_dir, "transactions.parquet")
        if not os.path.exists(file_path):
            return
        
        try:
            df = pd.read_parquet(file_path)
            for _, row in df.iterrows():
                try:
                    # Convertir Series a dict
                    row_dict = row.to_dict()
                    transaccion = Transaccion.from_dict(row_dict)
                    self.concesionaria.agregar_transaccion(transaccion)
                except Exception as e:
                    self.logger.error(f"Error cargando transacción {row.get('id_transaccion', 'unknown')}: {e}")
        except Exception as e:
            self.logger.error(f"Error cargando archivo de transacciones: {e}")
    
    def save_transactions(self):
        """Guarda transacciones en CSV o Parquet"""
        if self.use_parquet:
            self._save_transactions_parquet()
        else:
            self._save_transactions_csv()
    
    def _save_transactions_csv(self):
        """Guarda transacciones en CSV"""
        file_path = os.path.join(self.data_dir, "transactions.csv")
        
        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as file:
                transacciones = list(self.concesionaria.transacciones)
                
                if not transacciones:
                    return
                
                # Obtener todos los campos posibles
                all_fields = set()
                for transaccion in transacciones:
                    all_fields.update(transaccion.to_dict().keys())
                
                # Escribir encabezados
                fieldnames = list(all_fields)
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                
                # Escribir datos
                for transaccion in transacciones:
                    transaccion_dict = transaccion.to_dict()
                    # Asegurar que todos los campos estén presentes
                    for field in fieldnames:
                        if field not in transaccion_dict:
                            transaccion_dict[field] = ''
                    writer.writerow(transaccion_dict)
        except Exception as e:
            self.logger.error(f"Error guardando archivo de transacciones: {e}")
    
    def _save_transactions_parquet(self):
        """Guarda transacciones en Parquet"""
        file_path = os.path.join(self.parquet_dir, "transactions.parquet")
        
        try:
            transacciones = list(self.concesionaria.transacciones)
            
            if not transacciones:
                return
            
            # Convertir a DataFrame
            data = []
            for transaccion in transacciones:
                data.append(transaccion.to_dict())
            
            df = pd.DataFrame(data)
            
            # Optimizar tipos de datos
            df = self._optimizar_tipos_transacciones(df)
            
            # Escribir Parquet
            df.to_parquet(file_path, compression='snappy', index=False)
            
        except Exception as e:
            self.logger.error(f"Error guardando archivo de transacciones: {e}")
    
    def _optimizar_tipos_usuarios(self, df: pd.DataFrame) -> pd.DataFrame:
        """Optimiza tipos de datos para usuarios"""
        df_optimizado = df.copy()
        
        # Convertir columnas numéricas
        if 'balance' in df_optimizado.columns:
            df_optimizado['balance'] = pd.to_numeric(df_optimizado['balance'], errors='coerce')
        
        if 'salario' in df_optimizado.columns:
            df_optimizado['salario'] = pd.to_numeric(df_optimizado['salario'], errors='coerce')
        
        if 'comision_total' in df_optimizado.columns:
            df_optimizado['comision_total'] = pd.to_numeric(df_optimizado['comision_total'], errors='coerce')
        
        # Convertir columnas de texto a categorías
        columnas_categoria = ['tipo_usuario', 'cargo', 'nivel_acceso']
        for col in columnas_categoria:
            if col in df_optimizado.columns:
                df_optimizado[col] = df_optimizado[col].astype('category')
        
        # Convertir fechas
        if 'fecha_registro' in df_optimizado.columns:
            df_optimizado['fecha_registro'] = pd.to_datetime(df_optimizado['fecha_registro'], errors='coerce')
        
        if 'fecha_contratacion' in df_optimizado.columns:
            df_optimizado['fecha_contratacion'] = pd.to_datetime(df_optimizado['fecha_contratacion'], errors='coerce')
        
        return df_optimizado
    
    def _optimizar_tipos_vehiculos(self, df: pd.DataFrame) -> pd.DataFrame:
        """Optimiza tipos de datos para vehículos"""
        df_optimizado = df.copy()
        
        # Convertir columnas numéricas
        if 'año' in df_optimizado.columns:
            df_optimizado['año'] = pd.to_numeric(df_optimizado['año'], errors='coerce')
        
        if 'precio' in df_optimizado.columns:
            df_optimizado['precio'] = pd.to_numeric(df_optimizado['precio'], errors='coerce')
        
        if 'kilometraje' in df_optimizado.columns:
            df_optimizado['kilometraje'] = pd.to_numeric(df_optimizado['kilometraje'], errors='coerce')
        
        # Convertir columnas específicas de automóviles
        if 'puertas' in df_optimizado.columns:
            df_optimizado['puertas'] = pd.to_numeric(df_optimizado['puertas'], errors='coerce')
        
        if 'cilindrada' in df_optimizado.columns:
            df_optimizado['cilindrada'] = pd.to_numeric(df_optimizado['cilindrada'], errors='coerce')
        
        if 'carga_kg' in df_optimizado.columns:
            df_optimizado['carga_kg'] = pd.to_numeric(df_optimizado['carga_kg'], errors='coerce')
        
        if 'ejes' in df_optimizado.columns:
            df_optimizado['ejes'] = pd.to_numeric(df_optimizado['ejes'], errors='coerce')
        
        # Convertir columnas de texto a categorías
        columnas_categoria = ['marca', 'modelo', 'color', 'tipo_vehiculo', 'estado']
        for col in columnas_categoria:
            if col in df_optimizado.columns:
                df_optimizado[col] = df_optimizado[col].astype('category')
        
        return df_optimizado
    
    def _optimizar_tipos_transacciones(self, df: pd.DataFrame) -> pd.DataFrame:
        """Optimiza tipos de datos para transacciones"""
        df_optimizado = df.copy()
        
        # Convertir columnas numéricas
        if 'monto' in df_optimizado.columns:
            df_optimizado['monto'] = pd.to_numeric(df_optimizado['monto'], errors='coerce')
        
        if 'comision' in df_optimizado.columns:
            df_optimizado['comision'] = pd.to_numeric(df_optimizado['comision'], errors='coerce')
        
        # Convertir fechas
        if 'fecha' in df_optimizado.columns:
            df_optimizado['fecha'] = pd.to_datetime(df_optimizado['fecha'], errors='coerce')
        
        # Convertir columnas de texto a categorías
        columnas_categoria = ['tipo_transaccion', 'estado']
        for col in columnas_categoria:
            if col in df_optimizado.columns:
                df_optimizado[col] = df_optimizado[col].astype('category')
        
        return df_optimizado
    
    def get_concesionaria(self) -> Concesionaria:
        """Retorna la instancia de la concesionaria"""
        return self.concesionaria
    
    def get_dataframe_vehiculos(self) -> pd.DataFrame:
        """Retorna un DataFrame con todos los vehículos para el motor de búsqueda"""
        vehiculos = list(self.concesionaria.vehiculos.values())
        
        if not vehiculos:
            return pd.DataFrame()
        
        data = []
        for vehiculo in vehiculos:
            data.append(vehiculo.to_dict())
        
        df = pd.DataFrame(data)
        return self._optimizar_tipos_vehiculos(df)
    
    def migrar_a_parquet(self) -> Dict[str, bool]:
        """
        Migra todos los archivos CSV a Parquet.
        
        Returns:
            Dict[str, bool]: Resultado de cada migración
        """
        from src.data.migrations import DataMigration
        
        migrator = DataMigration(self.data_dir)
        return migrator.migrar_todos_los_csv() 