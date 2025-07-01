"""
Gestor de datos para manejar archivos CSV
"""

import csv
import os
from typing import List, Dict, Any
from datetime import datetime

from models.concesionaria import Concesionaria
from models.persona import Cliente, Empleado, Administrador
from models.vehiculo import Vehiculo, Automovil, Motocicleta, Camion
from models.transaccion import Transaccion

class DataManager:
    """Gestor de datos para manejar archivos CSV"""
    
    def __init__(self):
        """Inicializa el gestor de datos"""
        self.concesionaria = Concesionaria()
        self.data_dir = "data"
        self.ensure_data_directory()
    
    def ensure_data_directory(self):
        """Asegura que existe el directorio de datos"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def initialize_data(self):
        """Inicializa los datos con información de ejemplo si no existen"""
        self.load_all_data()
        
        # Si no hay empleados o administradores, crear datos de ejemplo completos
        if not self.concesionaria.empleados or not self.concesionaria.administradores:
            print("Creando datos de ejemplo completos...")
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
        """Carga todos los datos desde archivos CSV"""
        self.load_users()
        self.load_vehicles()
        self.load_transactions()
    
    def save_all_data(self):
        """Guarda todos los datos en archivos CSV"""
        self.save_users()
        self.save_vehicles()
        self.save_transactions()
    
    def load_users(self):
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
                        print(f"Error cargando usuario {row.get('id_persona', 'unknown')}: {e}")
        except Exception as e:
            print(f"Error cargando archivo de usuarios: {e}")
    
    def save_users(self):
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
            print(f"Error guardando archivo de usuarios: {e}")
    
    def load_vehicles(self):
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
                        print(f"Error cargando vehículo {row.get('id_vehiculo', 'unknown')}: {e}")
        except Exception as e:
            print(f"Error cargando archivo de vehículos: {e}")
    
    def save_vehicles(self):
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
            print(f"Error guardando archivo de vehículos: {e}")
    
    def load_transactions(self):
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
                        print(f"Error cargando transacción {row.get('id_transaccion', 'unknown')}: {e}")
        except Exception as e:
            print(f"Error cargando archivo de transacciones: {e}")
    
    def save_transactions(self):
        """Guarda transacciones en CSV"""
        file_path = os.path.join(self.data_dir, "transactions.csv")
        
        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as file:
                transacciones = self.concesionaria.transacciones
                
                if not transacciones:
                    return
                
                # Escribir encabezados
                fieldnames = transacciones[0].to_dict().keys()
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                
                # Escribir datos
                for transaccion in transacciones:
                    writer.writerow(transaccion.to_dict())
        except Exception as e:
            print(f"Error guardando archivo de transacciones: {e}")
    
    def get_concesionaria(self) -> Concesionaria:
        """Retorna la instancia de la concesionaria"""
        return self.concesionaria 