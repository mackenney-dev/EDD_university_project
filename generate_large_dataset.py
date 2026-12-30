#!/usr/bin/env python3
"""
Script para generar un dataset grande para la concesionaria
Genera: 30,000 vehículos, 500 usuarios, 10,000 transacciones
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os
import sys

# Agregar el directorio raíz al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.persona import Cliente, Empleado, Administrador
from models.vehiculo import Automovil, Motocicleta, Camion
from models.transaccion import Transaccion

class LargeDatasetGenerator:
    """Generador de datasets grandes para la concesionaria"""
    
    def __init__(self):
        """Inicializa el generador"""
        self.data_dir = "data"
        self.ensure_data_directory()
        
        # Datos para generar
        self.marcas_autos = [
            "Toyota", "Honda", "Nissan", "Ford", "Chevrolet", "Hyundai", 
            "Kia", "Mazda", "Subaru", "Mitsubishi", "Volkswagen", "BMW",
            "Mercedes-Benz", "Audi", "Volvo", "Lexus", "Infiniti", "Acura"
        ]
        
        self.modelos_autos = {
            "Toyota": ["Corolla", "Camry", "RAV4", "Highlander", "Tacoma", "Tundra", "Prius", "Avalon"],
            "Honda": ["Civic", "Accord", "CR-V", "Pilot", "Ridgeline", "Insight", "Passport", "HR-V"],
            "Nissan": ["Sentra", "Altima", "Maxima", "Rogue", "Murano", "Pathfinder", "Frontier", "Titan"],
            "Ford": ["Focus", "Fusion", "Escape", "Explorer", "F-150", "Mustang", "Edge", "Expedition"],
            "Chevrolet": ["Cruze", "Malibu", "Equinox", "Traverse", "Silverado", "Camaro", "Tahoe", "Suburban"],
            "Hyundai": ["Elantra", "Sonata", "Tucson", "Santa Fe", "Palisade", "Accent", "Veloster", "Kona"],
            "Kia": ["Forte", "K5", "Sportage", "Telluride", "Sorento", "Rio", "Stinger", "Soul"],
            "Mazda": ["Mazda3", "Mazda6", "CX-5", "CX-9", "MX-5", "CX-30", "CX-50", "MX-30"]
        }
        
        self.marcas_motos = [
            "Yamaha", "Honda", "Kawasaki", "Suzuki", "Harley-Davidson", 
            "Ducati", "BMW", "KTM", "Triumph", "Aprilia"
        ]
        
        self.modelos_motos = {
            "Yamaha": ["YZF-R3", "YZF-R6", "YZF-R1", "MT-07", "MT-09", "Tracer 900", "XSR700", "TMAX"],
            "Honda": ["CBR 600RR", "CBR 1000RR", "CB650R", "CB1000R", "Africa Twin", "Gold Wing", "Rebel 500", "NC750X"],
            "Kawasaki": ["Ninja 400", "Ninja 650", "Ninja ZX-6R", "Ninja ZX-10R", "Z650", "Z900", "Versys 650", "Vulcan S"],
            "Suzuki": ["GSX-R750", "GSX-R1000", "GSX-S750", "GSX-S1000", "V-Strom 650", "V-Strom 1000", "Burgman 400", "Hayabusa"]
        }
        
        self.marcas_camiones = [
            "Volvo", "Scania", "Mercedes", "MAN", "Iveco", "DAF", 
            "Renault", "Peterbilt", "Kenworth", "Freightliner"
        ]
        
        self.modelos_camiones = {
            "Volvo": ["FH16", "FH", "FM", "FL", "FE", "VNR", "VNL", "VNX"],
            "Scania": ["R500", "R580", "G500", "G580", "P500", "P580", "T500", "T580"],
            "Mercedes": ["Actros", "Arocs", "Atego", "Econic", "Unimog", "Zetros", "Sprinter", "Vario"],
            "MAN": ["TGX", "TGS", "TGM", "TGL", "eTGM", "eTGS", "eTGX", "eTGS"]
        }
        
        self.colores = ["Blanco", "Negro", "Gris", "Azul", "Rojo", "Verde", "Plata", "Dorado", "Marrón", "Naranja"]
        self.combustibles = ["gasolina", "diesel", "eléctrico", "híbrido"]
        self.transmisiones = ["manual", "automático", "CVT"]
        
        # Nombres y apellidos para usuarios
        self.nombres = [
            "Juan", "María", "Carlos", "Ana", "Luis", "Patricia", "Roberto", "Carmen",
            "Miguel", "Sofia", "Diego", "Elena", "Fernando", "Isabel", "Ricardo", "Lucía",
            "Alejandro", "Valentina", "Andrés", "Camila", "Daniel", "Natalia", "Francisco", "Gabriela",
            "Javier", "Mariana", "Pablo", "Daniela", "Sergio", "Carolina", "Manuel", "Andrea",
            "Héctor", "Paula", "Raúl", "Monica", "Eduardo", "Claudia", "Alberto", "Verónica"
        ]
        
        self.apellidos = [
            "González", "Rodríguez", "Gómez", "Fernández", "López", "Díaz", "Martínez", "Pérez",
            "García", "Sánchez", "Romero", "Sosa", "Torres", "Álvarez", "Ruiz", "Ramírez",
            "Flores", "Acosta", "Benítez", "Medina", "Herrera", "Suárez", "Aguirre", "Pereyra",
            "Gutiérrez", "Soto", "Castro", "Vargas", "Rojas", "Mendoza", "Silva", "Cruz",
            "Morales", "Ortiz", "Cárdenas", "Moreno", "Jiménez", "Espinoza", "Reyes", "Núñez"
        ]
    
    def ensure_data_directory(self):
        """Asegura que existe el directorio de datos"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def generar_usuarios(self, num_usuarios=500):
        """Genera usuarios aleatorios"""
        print(f"Generando {num_usuarios} usuarios...")
        
        usuarios = []
        
        # Generar clientes (70% del total)
        num_clientes = int(num_usuarios * 0.7)
        for i in range(num_clientes):
            id_persona = f"1{str(i+1).zfill(3)}"
            nombre = random.choice(self.nombres)
            apellido = random.choice(self.apellidos)
            email = f"{nombre.lower()}.{apellido.lower()}@email.com"
            telefono = f"+569{random.randint(10000000, 99999999)}"
            direccion = f"Av. {random.choice(['Providencia', 'Las Condes', 'Vitacura', 'Ñuñoa', 'Macul'])} {random.randint(100, 9999)}"
            balance = random.uniform(10000000, 100000000)
            
            cliente = Cliente(id_persona, nombre, apellido, email, telefono, direccion, balance)
            usuarios.append(cliente)
        
        # Generar empleados (25% del total)
        num_empleados = int(num_usuarios * 0.25)
        cargos = ["Vendedor", "Vendedor Senior", "Asesor Comercial", "Gerente de Ventas", "Supervisor"]
        
        for i in range(num_empleados):
            id_persona = f"2{str(i+1).zfill(3)}"
            nombre = random.choice(self.nombres)
            apellido = random.choice(self.apellidos)
            email = f"{nombre.lower()}.{apellido.lower()}@example.com"
            telefono = f"+569{random.randint(10000000, 99999999)}"
            cargo = random.choice(cargos)
            salario = random.uniform(500000, 1500000)
            
            empleado = Empleado(id_persona, nombre, apellido, email, telefono, cargo, salario)
            usuarios.append(empleado)
        
        # Generar administradores (5% del total)
        num_admin = num_usuarios - num_clientes - num_empleados
        for i in range(num_admin):
            id_persona = f"3{str(i+1).zfill(3)}"
            nombre = random.choice(self.nombres)
            apellido = random.choice(self.apellidos)
            email = f"{nombre.lower()}.{apellido.lower()}@example.com"
            telefono = f"+569{random.randint(10000000, 99999999)}"
            nivel_acceso = random.choice(["completo", "intermedio", "básico"])
            
            admin = Administrador(id_persona, nombre, apellido, email, telefono, nivel_acceso)
            usuarios.append(admin)
        
        # Convertir a DataFrame
        usuarios_data = [usuario.to_dict() for usuario in usuarios]
        df_usuarios = pd.DataFrame(usuarios_data)
        
        # Guardar en CSV
        df_usuarios.to_csv(os.path.join(self.data_dir, "users.csv"), index=False)
        print(f"✓ {len(usuarios)} usuarios generados y guardados en users.csv")
        
        return usuarios
    
    def generar_vehiculos(self, num_vehiculos=30000):
        """Genera vehículos aleatorios"""
        print(f"Generando {num_vehiculos} vehículos...")
        
        vehiculos = []
        
        # Distribución: 60% autos, 25% motos, 15% camiones
        num_autos = int(num_vehiculos * 0.6)
        num_motos = int(num_vehiculos * 0.25)
        num_camiones = num_vehiculos - num_autos - num_motos
        
        # Generar automóviles
        for i in range(num_autos):
            id_vehiculo = f"V{str(i+1).zfill(5)}"
            marca = random.choice(self.marcas_autos)
            modelo = random.choice(self.modelos_autos.get(marca, ["Modelo Genérico"]))
            año = random.randint(2015, 2024)
            color = random.choice(self.colores)
            precio = random.uniform(15000000, 45000000)
            puertas = int(random.choice([2, 4, 5]))
            combustible = random.choice(self.combustibles)
            transmision = random.choice(self.transmisiones)
            aire_acondicionado = random.choice([True, False])
            kilometraje = int(random.randint(0, 150000))
            
            auto = Automovil(
                id_vehiculo, marca, modelo, año, color, precio,
                puertas, combustible, transmision, aire_acondicionado,
                "disponible", kilometraje
            )
            vehiculos.append(auto)
        
        # Generar motocicletas
        for i in range(num_motos):
            id_vehiculo = f"M{str(i+1).zfill(5)}"
            marca = random.choice(self.marcas_motos)
            modelo = random.choice(self.modelos_motos.get(marca, ["Modelo Genérico"]))
            año = random.randint(2018, 2024)
            color = random.choice(self.colores)
            precio = random.uniform(5000000, 25000000)
            cilindrada = int(random.choice([125, 250, 300, 400, 500, 600, 750, 1000]))
            manubrio = random.choice(["estándar", "deportivo", "cruiser"])
            tipo_moto = random.choice(["deportiva", "touring", "naked", "cruiser", "adventure"])
            capacidad_tanque = float(random.uniform(10.0, 25.0))
            kilometraje = int(random.randint(0, 50000))
            
            moto = Motocicleta(
                id_vehiculo, marca, modelo, año, color, precio,
                cilindrada, manubrio, tipo_moto, capacidad_tanque,
                "disponible", kilometraje
            )
            vehiculos.append(moto)
        
        # Generar camiones
        for i in range(num_camiones):
            id_vehiculo = f"C{str(i+1).zfill(5)}"
            marca = random.choice(self.marcas_camiones)
            modelo = random.choice(self.modelos_camiones.get(marca, ["Modelo Genérico"]))
            año = random.randint(2015, 2024)
            color = random.choice(self.colores)
            precio = random.uniform(35000000, 80000000)
            carga_kg = int(random.choice([5000, 10000, 15000, 20000, 25000, 30000]))
            ejes = int(random.choice([2, 3, 4]))
            tipo_camion = random.choice(["volquete", "furgón", "cisterna", "plataforma", "contenedor"])
            altura_maxima = float(random.uniform(3.5, 4.5))
            kilometraje = int(random.randint(0, 300000))
            
            camion = Camion(
                id_vehiculo, marca, modelo, año, color, precio,
                carga_kg, ejes, tipo_camion, altura_maxima,
                "disponible", kilometraje
            )
            vehiculos.append(camion)
        
        # Convertir a DataFrame
        vehiculos_data = [vehiculo.to_dict() for vehiculo in vehiculos]
        df_vehiculos = pd.DataFrame(vehiculos_data)
        
        # Guardar en CSV
        df_vehiculos.to_csv(os.path.join(self.data_dir, "vehicles.csv"), index=False)
        print(f"✓ {len(vehiculos)} vehículos generados y guardados en vehicles.csv")
        
        return vehiculos
    
    def generar_transacciones(self, num_transacciones=10000, usuarios=None, vehiculos=None):
        """Genera transacciones aleatorias"""
        print(f"Generando {num_transacciones} transacciones...")
        
        if not usuarios or not vehiculos:
            print("Error: Se requieren usuarios y vehículos para generar transacciones")
            return []
        
        # Separar usuarios por tipo
        clientes = [u for u in usuarios if isinstance(u, Cliente)]
        empleados = [u for u in usuarios if isinstance(u, Empleado)]
        
        if not clientes or not empleados:
            print("Error: Se requieren clientes y empleados para generar transacciones")
            return []
        
        transacciones = []
        fecha_inicio = datetime(2020, 1, 1)
        fecha_fin = datetime.now()
        
        for i in range(num_transacciones):
            # Generar fecha aleatoria
            fecha = fecha_inicio + timedelta(
                days=random.randint(0, (fecha_fin - fecha_inicio).days),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )
            
            # Seleccionar vehículo aleatorio
            vehiculo = random.choice(vehiculos)
            
            # Seleccionar cliente y empleado aleatorios
            cliente = random.choice(clientes)
            empleado = random.choice(empleados)
            
            # Generar ID de transacción
            id_transaccion = f"TXN{str(i+1).zfill(6)}"
            
            # Calcular comisión (5% del precio)
            comision = vehiculo.precio * 0.05
            
            # Crear transacción
            transaccion = Transaccion(
                id_transaccion=id_transaccion,
                fecha=fecha,
                tipo="compra",
                id_vehiculo=vehiculo.id_vehiculo,
                tipo_vehiculo=vehiculo.get_tipo_vehiculo(),
                id_cliente=cliente.id_persona,
                id_empleado=empleado.id_persona,
                monto=vehiculo.precio,
                comision=comision
            )
            
            transacciones.append(transaccion)
            
            # Marcar vehículo como vendido
            vehiculo.marcar_vendido()
            
            # Actualizar historiales
            cliente.agregar_compra(transaccion)
            empleado.agregar_venta(transaccion)
        
        # Convertir a DataFrame
        transacciones_data = [t.to_dict() for t in transacciones]
        df_transacciones = pd.DataFrame(transacciones_data)
        
        # Guardar en CSV
        df_transacciones.to_csv(os.path.join(self.data_dir, "transactions.csv"), index=False)
        print(f"✓ {len(transacciones)} transacciones generadas y guardadas en transactions.csv")
        
        return transacciones
    
    def generar_dataset_completo(self):
        """Genera el dataset completo"""
        print("🚀 Iniciando generación de dataset grande para la concesionaria...")
        print("=" * 60)
        
        # Generar usuarios
        usuarios = self.generar_usuarios(500)
        
        # Generar vehículos
        vehiculos = self.generar_vehiculos(30000)
        
        # Generar transacciones
        transacciones = self.generar_transacciones(10000, usuarios, vehiculos)
        
        print("=" * 60)
        print("✅ Dataset generado exitosamente!")
        print(f"📊 Resumen:")
        print(f"   - Usuarios: {len(usuarios)}")
        print(f"   - Vehículos: {len(vehiculos)}")
        print(f"   - Transacciones: {len(transacciones)}")
        print(f"   - Archivos generados en: {self.data_dir}/")
        print("=" * 60)

def main():
    """Función principal"""
    generator = LargeDatasetGenerator()
    generator.generar_dataset_completo()

if __name__ == "__main__":
    main() 