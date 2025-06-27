import pandas as pd
import os
from typing import List, Dict, Any, Optional, Union
from models.automovil import Automovil
from models.motocicleta import Motocicleta
from models.camion import Camion
from models.cliente import Cliente
from models.empleado import Empleado


class CSVManager:
    """
    Gestor centralizado para el manejo de archivos CSV y sincronización
    con objetos del modelo de la concesionaria.
    """

    def __init__(self, base_path: str = "."):
        """
        Inicializar el gestor de CSV.
        
        Args:
            base_path: Directorio base donde se encuentran los archivos CSV
        """
        self.base_path = base_path
        self.csv_files = {
            'automoviles': os.path.join(base_path, 'automoviles.csv'),
            'motocicletas': os.path.join(base_path, 'motocicletas.csv'),
            'camiones': os.path.join(base_path, 'camiones.csv'),
            'clientes': os.path.join(base_path, 'clientes.csv'),
            'empleados': os.path.join(base_path, 'empleados.csv'),
            'ventas': os.path.join(base_path, 'ventas.csv')
        }
        
        # Definir esquemas de columnas para cada tipo
        self.schemas = {
            'automoviles': ['ID', 'Marca', 'Modelo', 'Año', 'Color', 'Precio', 'Puertas', 'Combustible', 'Disponible'],
            'motocicletas': ['ID', 'Marca', 'Modelo', 'Año', 'Color', 'Precio', 'Cilindrada', 'Manubrio', 'Disponible'],
            'camiones': ['ID', 'Marca', 'Modelo', 'Año', 'Color', 'Precio', 'Carga_kg', 'Ejes', 'Disponible'],
            'clientes': ['ID', 'Nombre', 'Apellido', 'DNI', 'Telefono', 'Credito'],
            'empleados': ['ID', 'Nombre', 'Apellido', 'DNI', 'Telefono', 'ID_Empleado', 'Puesto', 'Salario'],
            'ventas': ['ID_Venta', 'ID_Vehiculo', 'ID_Cliente', 'ID_Empleado', 'Fecha', 'Precio_Venta', 'Tipo_Vehiculo']
        }
        
        self.initialize_csv_files()

    def initialize_csv_files(self):
        """Inicializar archivos CSV con headers si no existen."""
        for file_type, file_path in self.csv_files.items():
            if not os.path.exists(file_path):
                # Crear archivo vacío con headers
                df_empty = pd.DataFrame(columns=self.schemas[file_type])
                df_empty.to_csv(file_path, index=False)
                print(f"Archivo CSV creado: {file_path}")

    def load_dataframe(self, file_type: str) -> pd.DataFrame:
        """
        Cargar DataFrame desde archivo CSV.
        
        Args:
            file_type: Tipo de archivo ('automoviles', 'motocicletas', etc.)
            
        Returns:
            DataFrame con los datos cargados
        """
        if file_type not in self.csv_files:
            raise ValueError(f"Tipo de archivo no válido: {file_type}")
        
        try:
            df = pd.read_csv(self.csv_files[file_type])
            # Asegurar que las columnas esperadas existen
            for col in self.schemas[file_type]:
                if col not in df.columns:
                    df[col] = None
            return df
        except FileNotFoundError:
            # Crear DataFrame vacío si el archivo no existe
            return pd.DataFrame(columns=self.schemas[file_type])
        except Exception as e:
            print(f"Error al cargar {file_type}: {e}")
            return pd.DataFrame(columns=self.schemas[file_type])

    def save_dataframe(self, df: pd.DataFrame, file_type: str) -> bool:
        """
        Guardar DataFrame en archivo CSV.
        
        Args:
            df: DataFrame a guardar
            file_type: Tipo de archivo
            
        Returns:
            True si se guardó exitosamente, False en caso contrario
        """
        if file_type not in self.csv_files:
            raise ValueError(f"Tipo de archivo no válido: {file_type}")
        
        try:
            # Asegurar que el DataFrame tiene las columnas correctas
            df_to_save = df.copy()
            for col in self.schemas[file_type]:
                if col not in df_to_save.columns:
                    df_to_save[col] = None
            
            # Reordenar columnas según el esquema
            df_to_save = df_to_save[self.schemas[file_type]]
            df_to_save.to_csv(self.csv_files[file_type], index=False)
            return True
        except Exception as e:
            print(f"Error al guardar {file_type}: {e}")
            return False

    def get_next_id(self, file_type: str) -> int:
        """
        Obtener el siguiente ID disponible para un tipo de archivo.
        
        Args:
            file_type: Tipo de archivo
            
        Returns:
            Siguiente ID disponible
        """
        df = self.load_dataframe(file_type)
        if df.empty or 'ID' not in df.columns:
            return 1
        
        return int(df['ID'].max()) + 1 if not df['ID'].isna().all() else 1

    # Métodos específicos para vehículos
    def load_vehicles(self, vehicle_type: str, available_only: bool = True) -> List[Union[Automovil, Motocicleta, Camion]]:
        """
        Cargar vehículos desde CSV y convertirlos a objetos del modelo.
        
        Args:
            vehicle_type: Tipo de vehículo ('automoviles', 'motocicletas', 'camiones')
            available_only: Si True, solo cargar vehículos disponibles
            
        Returns:
            Lista de objetos vehículo
        """
        df = self.load_dataframe(vehicle_type)
        
        if available_only and 'Disponible' in df.columns:
            df = df[df['Disponible'] == True]
        
        vehicles = []
        
        for _, row in df.iterrows():
            try:
                if vehicle_type == 'automoviles':
                    vehicle = Automovil(
                        int(row['ID']), row['Marca'], row['Modelo'],
                        int(row['Año']), row['Color'], float(row['Precio']),
                        int(row['Puertas']), row['Combustible']
                    )
                elif vehicle_type == 'motocicletas':
                    vehicle = Motocicleta(
                        int(row['ID']), row['Marca'], row['Modelo'],
                        int(row['Año']), row['Color'], float(row['Precio']),
                        int(row['Cilindrada']), row['Manubrio']
                    )
                elif vehicle_type == 'camiones':
                    vehicle = Camion(
                        int(row['ID']), row['Marca'], row['Modelo'],
                        int(row['Año']), row['Color'], float(row['Precio']),
                        float(row['Carga_kg']), int(row['Ejes'])
                    )
                else:
                    continue
                
                # Establecer disponibilidad si existe la columna
                if 'Disponible' in row and not pd.isna(row['Disponible']):
                    if not row['Disponible']:
                        vehicle.vender()
                
                vehicles.append(vehicle)
                
            except Exception as e:
                print(f"Error al crear vehículo desde fila {row.get('ID', 'unknown')}: {e}")
                continue
        
        return vehicles

    def save_vehicle(self, vehicle: Union[Automovil, Motocicleta, Camion]) -> bool:
        """
        Guardar un vehículo en el CSV correspondiente.
        
        Args:
            vehicle: Objeto vehículo a guardar
            
        Returns:
            True si se guardó exitosamente
        """
        # Determinar tipo de vehículo
        if isinstance(vehicle, Automovil):
            vehicle_type = 'automoviles'
            vehicle_data = {
                'ID': vehicle.get_id(),
                'Marca': vehicle.get_marca(),
                'Modelo': vehicle.get_modelo(),
                'Año': vehicle.get_anio(),
                'Color': vehicle.get_color(),
                'Precio': vehicle.get_precio(),
                'Puertas': vehicle.get_num_puertas(),
                'Combustible': vehicle.get_tipo_combustible(),
                'Disponible': vehicle.esta_disponible()
            }
        elif isinstance(vehicle, Motocicleta):
            vehicle_type = 'motocicletas'
            vehicle_data = {
                'ID': vehicle.get_id(),
                'Marca': vehicle.get_marca(),
                'Modelo': vehicle.get_modelo(),
                'Año': vehicle.get_anio(),
                'Color': vehicle.get_color(),
                'Precio': vehicle.get_precio(),
                'Cilindrada': vehicle.get_cilindrada(),
                'Manubrio': vehicle.get_tipo_manubrio(),
                'Disponible': vehicle.esta_disponible()
            }
        elif isinstance(vehicle, Camion):
            vehicle_type = 'camiones'
            vehicle_data = {
                'ID': vehicle.get_id(),
                'Marca': vehicle.get_marca(),
                'Modelo': vehicle.get_modelo(),
                'Año': vehicle.get_anio(),
                'Color': vehicle.get_color(),
                'Precio': vehicle.get_precio(),
                'Carga_kg': vehicle.get_capacidad_carga(),
                'Ejes': vehicle.get_num_ejes(),
                'Disponible': vehicle.esta_disponible()
            }
        else:
            print(f"Tipo de vehículo no reconocido: {type(vehicle)}")
            return False

        # Cargar DataFrame existente
        df = self.load_dataframe(vehicle_type)
        
        # Verificar si el vehículo ya existe
        if not df.empty and 'ID' in df.columns:
            existing_index = df[df['ID'] == vehicle.get_id()].index
            if len(existing_index) > 0:
                # Actualizar vehículo existente
                for key, value in vehicle_data.items():
                    df.loc[existing_index[0], key] = value
            else:
                # Agregar nuevo vehículo
                df = pd.concat([df, pd.DataFrame([vehicle_data])], ignore_index=True)
        else:
            # DataFrame vacío, agregar primer vehículo
            df = pd.DataFrame([vehicle_data])

        return self.save_dataframe(df, vehicle_type)

    def update_vehicle_availability(self, vehicle_id: int, available: bool) -> bool:
        """
        Actualizar la disponibilidad de un vehículo en todos los tipos.
        
        Args:
            vehicle_id: ID del vehículo
            available: Nueva disponibilidad
            
        Returns:
            True si se actualizó exitosamente
        """
        for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
            df = self.load_dataframe(vehicle_type)
            
            if not df.empty and 'ID' in df.columns:
                mask = df['ID'] == vehicle_id
                if mask.any():
                    df.loc[mask, 'Disponible'] = available
                    return self.save_dataframe(df, vehicle_type)
        
        return False

    def delete_vehicle(self, vehicle_id: int) -> bool:
        """
        Eliminar un vehículo de todos los CSV.
        
        Args:
            vehicle_id: ID del vehículo a eliminar
            
        Returns:
            True si se eliminó exitosamente
        """
        for vehicle_type in ['automoviles', 'motocicletas', 'camiones']:
            df = self.load_dataframe(vehicle_type)
            
            if not df.empty and 'ID' in df.columns:
                mask = df['ID'] == vehicle_id
                if mask.any():
                    df = df[~mask]
                    return self.save_dataframe(df, vehicle_type)
        
        return False

    def search_vehicles(self, search_term: str, vehicle_type: Optional[str] = None) -> Dict[str, pd.DataFrame]:
        """
        Buscar vehículos por término en marca o modelo.
        
        Args:
            search_term: Término de búsqueda
            vehicle_type: Tipo específico de vehículo, None para buscar en todos
            
        Returns:
            Diccionario con resultados por tipo de vehículo
        """
        results = {}
        search_term = search_term.lower().strip()
        
        types_to_search = [vehicle_type] if vehicle_type else ['automoviles', 'motocicletas', 'camiones']
        
        for vtype in types_to_search:
            df = self.load_dataframe(vtype)
            
            if not df.empty:
                # Buscar en marca y modelo
                mask = (
                    df['Marca'].astype(str).str.lower().str.contains(search_term, na=False) |
                    df['Modelo'].astype(str).str.lower().str.contains(search_term, na=False)
                )
                
                filtered_df = df[mask]
                if not filtered_df.empty:
                    results[vtype] = filtered_df
        
        return results

    # Métodos para clientes y empleados
    def save_cliente(self, cliente: Cliente) -> bool:
        """Guardar cliente en CSV."""
        cliente_data = {
            'ID': cliente._Persona__id,
            'Nombre': cliente._Persona__nombre,
            'Apellido': cliente._Persona__apellido,
            'DNI': cliente._Persona__dni,
            'Telefono': cliente._Persona__telefono,
            'Credito': cliente._Cliente__credito_disponible
        }
        
        df = self.load_dataframe('clientes')
        
        # Verificar si el cliente ya existe
        if not df.empty and 'ID' in df.columns:
            existing_index = df[df['ID'] == cliente._Persona__id].index
            if len(existing_index) > 0:
                # Actualizar cliente existente
                for key, value in cliente_data.items():
                    df.loc[existing_index[0], key] = value
            else:
                # Agregar nuevo cliente
                df = pd.concat([df, pd.DataFrame([cliente_data])], ignore_index=True)
        else:
            # DataFrame vacío
            df = pd.DataFrame([cliente_data])

        return self.save_dataframe(df, 'clientes')

    def load_cliente(self, cliente_id: int) -> Optional[Cliente]:
        """Cargar cliente desde CSV por ID."""
        df = self.load_dataframe('clientes')
        
        if df.empty or 'ID' not in df.columns:
            return None
        
        cliente_row = df[df['ID'] == cliente_id]
        if cliente_row.empty:
            return None
        
        row = cliente_row.iloc[0]
        
        try:
            cliente = Cliente(
                int(row['ID']),
                row['Nombre'],
                row['Apellido'],
                row['DNI'],
                row['Telefono'],
                float(row['Credito'])
            )
            return cliente
        except Exception as e:
            print(f"Error al crear cliente desde CSV: {e}")
            return None

    def save_empleado(self, empleado: Empleado) -> bool:
        """Guardar empleado en CSV."""
        empleado_data = {
            'ID': empleado._Persona__id,
            'Nombre': empleado._Persona__nombre,
            'Apellido': empleado._Persona__apellido,
            'DNI': empleado._Persona__dni,
            'Telefono': empleado._Persona__telefono,
            'ID_Empleado': empleado._Empleado__id_empleado,
            'Puesto': empleado._Empleado__puesto,
            'Salario': empleado._Empleado__salario
        }
        
        df = self.load_dataframe('empleados')
        
        # Verificar si el empleado ya existe
        if not df.empty and 'ID' in df.columns:
            existing_index = df[df['ID'] == empleado._Persona__id].index
            if len(existing_index) > 0:
                # Actualizar empleado existente
                for key, value in empleado_data.items():
                    df.loc[existing_index[0], key] = value
            else:
                # Agregar nuevo empleado
                df = pd.concat([df, pd.DataFrame([empleado_data])], ignore_index=True)
        else:
            # DataFrame vacío
            df = pd.DataFrame([empleado_data])

        return self.save_dataframe(df, 'empleados')

    # Métodos para ventas
    def register_sale(self, vehicle_id: int, cliente_id: int, empleado_id: int, 
                     precio_venta: float, vehicle_type: str) -> bool:
        """
        Registrar una venta en el CSV de ventas.
        
        Args:
            vehicle_id: ID del vehículo vendido
            cliente_id: ID del cliente
            empleado_id: ID del empleado
            precio_venta: Precio de venta
            vehicle_type: Tipo de vehículo
            
        Returns:
            True si se registró exitosamente
        """
        from datetime import datetime
        
        # Obtener siguiente ID de venta
        venta_id = self.get_next_id('ventas')
        
        venta_data = {
            'ID_Venta': venta_id,
            'ID_Vehiculo': vehicle_id,
            'ID_Cliente': cliente_id,
            'ID_Empleado': empleado_id,
            'Fecha': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'Precio_Venta': precio_venta,
            'Tipo_Vehiculo': vehicle_type
        }
        
        df = self.load_dataframe('ventas')
        df = pd.concat([df, pd.DataFrame([venta_data])], ignore_index=True)
        
        # Guardar venta y actualizar disponibilidad del vehículo
        sale_saved = self.save_dataframe(df, 'ventas')
        vehicle_updated = self.update_vehicle_availability(vehicle_id, False)
        
        return sale_saved and vehicle_updated

    def get_sales_report(self, start_date: Optional[str] = None, 
                        end_date: Optional[str] = None) -> pd.DataFrame:
        """
        Obtener reporte de ventas con filtros opcionales de fecha.
        
        Args:
            start_date: Fecha de inicio (formato YYYY-MM-DD)
            end_date: Fecha de fin (formato YYYY-MM-DD)
            
        Returns:
            DataFrame con el reporte de ventas
        """
        df = self.load_dataframe('ventas')
        
        if df.empty:
            return df
        
        # Filtrar por fechas si se proporcionan
        if start_date or end_date:
            df['Fecha'] = pd.to_datetime(df['Fecha'])
            
            if start_date:
                df = df[df['Fecha'] >= start_date]
            if end_date:
                df = df[df['Fecha'] <= end_date]
        
        return df

    def get_database_stats(self) -> Dict[str, Any]:
        """Obtener estadísticas generales de la base de datos."""
        stats = {}
        
        for file_type in self.csv_files.keys():
            df = self.load_dataframe(file_type)
            stats[file_type] = {
                'total_registros': len(df),
                'archivo_existe': os.path.exists(self.csv_files[file_type]),
                'columnas': list(df.columns) if not df.empty else []
            }
            
            # Estadísticas específicas para vehículos
            if file_type in ['automoviles', 'motocicletas', 'camiones'] and not df.empty:
                if 'Disponible' in df.columns:
                    stats[file_type]['disponibles'] = len(df[df['Disponible'] == True])
                    stats[file_type]['vendidos'] = len(df[df['Disponible'] == False])
                
                if 'Precio' in df.columns:
                    stats[file_type]['precio_promedio'] = df['Precio'].mean()
                    stats[file_type]['precio_total_inventario'] = df['Precio'].sum()
        
        return stats

    def backup_data(self, backup_dir: str) -> bool:
        """
        Crear respaldo de todos los archivos CSV.
        
        Args:
            backup_dir: Directorio donde crear el respaldo
            
        Returns:
            True si se creó exitosamente
        """
        import shutil
        from datetime import datetime
        
        try:
            # Crear directorio de respaldo si no existe
            os.makedirs(backup_dir, exist_ok=True)
            
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            
            for file_type, file_path in self.csv_files.items():
                if os.path.exists(file_path):
                    backup_filename = f"{file_type}_{timestamp}.csv"
                    backup_path = os.path.join(backup_dir, backup_filename)
                    shutil.copy2(file_path, backup_path)
            
            print(f"Respaldo creado exitosamente en: {backup_dir}")
            return True
            
        except Exception as e:
            print(f"Error al crear respaldo: {e}")
            return False

    def restore_from_backup(self, backup_dir: str, timestamp: str) -> bool:
        """
        Restaurar datos desde un respaldo específico.
        
        Args:
            backup_dir: Directorio donde se encuentra el respaldo
            timestamp: Timestamp del respaldo a restaurar
            
        Returns:
            True si se restauró exitosamente
        """
        import shutil
        
        try:
            for file_type, file_path in self.csv_files.items():
                backup_filename = f"{file_type}_{timestamp}.csv"
                backup_path = os.path.join(backup_dir, backup_filename)
                
                if os.path.exists(backup_path):
                    shutil.copy2(backup_path, file_path)
                else:
                    print(f"Archivo de respaldo no encontrado: {backup_path}")
                    return False
            
            print(f"Datos restaurados exitosamente desde respaldo: {timestamp}")
            return True
            
        except Exception as e:
            print(f"Error al restaurar desde respaldo: {e}")
            return False