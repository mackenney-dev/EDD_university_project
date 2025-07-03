"""
Gestión de datos CSV para vehículos y usuarios
"""
import os
import pandas as pd
from tkinter import messagebox
from src.config import CSV_FILES


class CSVManager:
    """Clase para manejar operaciones con archivos CSV"""
    
    def __init__(self):
        self.csv_files = CSV_FILES
        self.init_csv_files()
    
    def init_csv_files(self):
        """Inicializar archivos CSV con datos de ejemplo si no existen"""
        # Crear directorio si no existe
        if not os.path.exists('.'):
            os.makedirs('.')
        
        # Datos de ejemplo para automóviles
        if not os.path.exists(self.csv_files['automoviles']):
            autos_data = {
                'ID': [1, 2, 3, 4, 5, 6],
                'Marca': ['Toyota', 'Honda', 'Ford', 'Chevrolet', 'Nissan', 'Hyundai'],
                'Modelo': ['Corolla', 'Civic', 'Focus', 'Cruze', 'Sentra', 'Elantra'],
                'Año': [2020, 2019, 2018, 2021, 2020, 2022],
                'Color': ['Blanco', 'Negro', 'Gris', 'Rojo', 'Azul', 'Plata'],
                'Precio': [15000.00, 17000.00, 13000.00, 18000.00, 16000.00, 19000.00],
                'Puertas': [4, 4, 4, 4, 4, 4],
                'Combustible': ['Gasolina', 'Gasolina', 'Diesel', 'Gasolina', 'Gasolina', 'Híbrido'],
                'Disponible': [True, True, True, True, True, True]
            }
            pd.DataFrame(autos_data).to_csv(self.csv_files['automoviles'], index=False)

        # Datos de ejemplo para motocicletas
        if not os.path.exists(self.csv_files['motocicletas']):
            motos_data = {
                'ID': [7, 8, 9, 10],
                'Marca': ['Yamaha', 'Honda', 'Kawasaki', 'Suzuki'],
                'Modelo': ['MT-07', 'CBR600RR', 'Ninja 300', 'GSX-R750'],
                'Año': [2022, 2021, 2020, 2019],
                'Color': ['Azul', 'Rojo', 'Verde', 'Negro'],
                'Precio': [7500.00, 9500.00, 5500.00, 8500.00],
                'Cilindrada': [689, 599, 296, 750],
                'Manubrio': ['Deportivo', 'Deportivo', 'Deportivo', 'Deportivo'],
                'Disponible': [True, True, True, True]
            }
            pd.DataFrame(motos_data).to_csv(self.csv_files['motocicletas'], index=False)

        # Datos de ejemplo para camiones
        if not os.path.exists(self.csv_files['camiones']):
            camiones_data = {
                'ID': [11, 12, 13],
                'Marca': ['Volvo', 'Mercedes-Benz', 'Scania'],
                'Modelo': ['FH', 'Actros', 'R-Series'],
                'Año': [2017, 2019, 2020],
                'Color': ['Blanco', 'Azul', 'Rojo'],
                'Precio': [45000.00, 55000.00, 60000.00],
                'Carga_kg': [20000, 25000, 30000],
                'Ejes': [4, 6, 6],
                'Disponible': [True, True, True]
            }
            pd.DataFrame(camiones_data).to_csv(self.csv_files['camiones'], index=False)

        # Archivo de transacciones
        if not os.path.exists(self.csv_files['transacciones']):
            transacciones_data = {
                'ID_Transaccion': [],
                'Fecha': [],
                'Tipo': [],  # 'Venta'
                'ID_Vehiculo': [],
                'Tipo_Vehiculo': [],
                'ID_Cliente': [],
                'ID_Empleado': [],
                'Monto': [],
                'Comision_Empleado': []
            }
            pd.DataFrame(transacciones_data).to_csv(self.csv_files['transacciones'], index=False)

    def load_vehicles_from_csv(self, vehicle_type):
        """Cargar vehículos desde archivo CSV específico"""
        try:
            if vehicle_type in self.csv_files:
                df = pd.read_csv(self.csv_files[vehicle_type])
                return df[df['Disponible'] == True]  # Solo vehículos disponibles
            return pd.DataFrame()
        except FileNotFoundError:
            messagebox.showerror("Error", f"No se encontró el archivo {self.csv_files[vehicle_type]}")
            return pd.DataFrame()
    
    def update_vehicle_availability(self, vehicle_id, vehicle_type, available=False):
        """Actualizar disponibilidad de un vehículo"""
        try:
            df_vehiculos = pd.read_csv(self.csv_files[vehicle_type])
            df_vehiculos.loc[df_vehiculos['ID'] == vehicle_id, 'Disponible'] = available
            df_vehiculos.to_csv(self.csv_files[vehicle_type], index=False)
            return True
        except Exception as e:
            print(f"Error actualizando vehículo: {e}")
            return False
    
    def registrar_transaccion(self, vehicle_id, vehicle_type, cliente_id, empleado_id, monto, tipo="venta"):
        """Registrar una transacción en el CSV"""
        try:
            # Cargar transacciones existentes
            df_trans = pd.read_csv(self.csv_files['transacciones'])
            
            # Generar nuevo ID de transacción
            if df_trans.empty:
                new_id = 1
            else:
                new_id = df_trans['ID_Transaccion'].max() + 1
            
            # Crear nueva transacción
            from datetime import datetime
            nueva_transaccion = {
                'ID_Transaccion': [new_id],
                'Fecha': [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
                'Tipo': [tipo.title()],
                'ID_Vehiculo': [vehicle_id],
                'Tipo_Vehiculo': [vehicle_type],
                'ID_Cliente': [cliente_id],
                'ID_Empleado': [empleado_id],
                'Monto': [monto],
                'Comision_Empleado': [monto * 0.05]  # 5% de comisión
            }
            
            # Agregar a DataFrame existente
            df_nueva = pd.DataFrame(nueva_transaccion)
            df_trans = pd.concat([df_trans, df_nueva], ignore_index=True)
            
            # Guardar
            df_trans.to_csv(self.csv_files['transacciones'], index=False)
            return True
            
        except Exception as e:
            print(f"Error registrando transacción: {e}")
            return False
