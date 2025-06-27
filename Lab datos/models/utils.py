#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Utilidades del Sistema de Concesionaria ChileAutos - Versión con Autenticación
===============================================================================

Script de utilidades para inicialización, mantenimiento y gestión
de datos del sistema de concesionaria con sistema completo de usuarios.

Autor: Sistema ChileAutos
Fecha: 2024
"""

import os
import pandas as pd
import shutil
from datetime import datetime, timedelta
import random
from typing import Dict, List, Any
import argparse
import sys
import hashlib


class SistemaUtils:
    """Clase principal para utilidades del sistema con autenticación."""
    
    def __init__(self, base_path: str = "."):
        """
        Inicializar utilidades del sistema.
        
        Args:
            base_path: Directorio base donde se encuentran los archivos
        """
        self.base_path = base_path
        self.csv_files = {
            'automoviles': 'automoviles.csv',
            'motocicletas': 'motocicletas.csv',
            'camiones': 'camiones.csv',
            'clientes_auth': 'clientes_auth.csv',
            'empleados_auth': 'empleados_auth.csv',
            'administradores_auth': 'administradores_auth.csv',
            'transacciones': 'transacciones.csv'
        }

    def hash_password(self, password: str) -> str:
        """Crear hash de la contraseña"""
        return hashlib.sha256(password.encode()).hexdigest()

    def inicializar_datos_ejemplo(self, forzar: bool = False):
        """
        Inicializar archivos CSV con datos de ejemplo completos.
        
        Args:
            forzar: Si True, sobrescribe archivos existentes
        """
        print("🚀 Inicializando datos de ejemplo...")
        
        # Verificar si ya existen archivos
        archivos_existentes = []
        for archivo in self.csv_files.values():
            if os.path.exists(os.path.join(self.base_path, archivo)):
                archivos_existentes.append(archivo)
        
        if archivos_existentes and not forzar:
            print(f"⚠️  Los siguientes archivos ya existen: {', '.join(archivos_existentes)}")
            respuesta = input("¿Desea sobrescribirlos? (s/n): ").lower()
            if respuesta not in ['s', 'si', 'sí', 'y', 'yes']:
                print("❌ Operación cancelada.")
                return False
        
        # Crear datos de ejemplo
        self._crear_automoviles_ejemplo()
        self._crear_motocicletas_ejemplo()
        self._crear_camiones_ejemplo()
        self._crear_clientes_auth_ejemplo()
        self._crear_empleados_auth_ejemplo()
        self._crear_administradores_auth_ejemplo()
        self._crear_transacciones_ejemplo()
        
        print("✅ Datos de ejemplo inicializados correctamente.")
        return True

    def _crear_automoviles_ejemplo(self):
        """Crear datos de ejemplo para automóviles."""
        automoviles_data = [
            # Vehículos económicos
            {'ID': 1, 'Marca': 'Toyota', 'Modelo': 'Corolla', 'Año': 2020, 'Color': 'Blanco', 'Precio': 15000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 2, 'Marca': 'Honda', 'Modelo': 'Civic', 'Año': 2019, 'Color': 'Negro', 'Precio': 17000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 3, 'Marca': 'Nissan', 'Modelo': 'Sentra', 'Año': 2021, 'Color': 'Azul', 'Precio': 16500.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 4, 'Marca': 'Chevrolet', 'Modelo': 'Cruze', 'Año': 2020, 'Color': 'Rojo', 'Precio': 18000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 5, 'Marca': 'Hyundai', 'Modelo': 'Elantra', 'Año': 2022, 'Color': 'Plata', 'Precio': 19000.00, 'Puertas': 4, 'Combustible': 'Híbrido', 'Disponible': True},
            
            # Vehículos de gama media
            {'ID': 6, 'Marca': 'Ford', 'Modelo': 'Focus', 'Año': 2018, 'Color': 'Gris', 'Precio': 13000.00, 'Puertas': 4, 'Combustible': 'Diesel', 'Disponible': True},
            {'ID': 7, 'Marca': 'Volkswagen', 'Modelo': 'Jetta', 'Año': 2021, 'Color': 'Blanco', 'Precio': 21000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 8, 'Marca': 'Mazda', 'Modelo': 'Mazda3', 'Año': 2020, 'Color': 'Rojo', 'Precio': 20000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 9, 'Marca': 'Kia', 'Modelo': 'Forte', 'Año': 2019, 'Color': 'Negro', 'Precio': 16000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 10, 'Marca': 'Subaru', 'Modelo': 'Impreza', 'Año': 2021, 'Color': 'Azul', 'Precio': 22000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            
            # SUVs y vehículos de lujo
            {'ID': 11, 'Marca': 'Toyota', 'Modelo': 'RAV4', 'Año': 2022, 'Color': 'Verde', 'Precio': 28000.00, 'Puertas': 5, 'Combustible': 'Híbrido', 'Disponible': True},
            {'ID': 12, 'Marca': 'Honda', 'Modelo': 'CR-V', 'Año': 2021, 'Color': 'Blanco', 'Precio': 26000.00, 'Puertas': 5, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 13, 'Marca': 'BMW', 'Modelo': 'Serie 3', 'Año': 2020, 'Color': 'Negro', 'Precio': 35000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 14, 'Marca': 'Mercedes-Benz', 'Modelo': 'Clase C', 'Año': 2021, 'Color': 'Plata', 'Precio': 40000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            {'ID': 15, 'Marca': 'Audi', 'Modelo': 'A4', 'Año': 2022, 'Color': 'Gris', 'Precio': 42000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': True},
            
            # Algunos vehículos ya vendidos
            {'ID': 16, 'Marca': 'Toyota', 'Modelo': 'Camry', 'Año': 2019, 'Color': 'Azul', 'Precio': 24000.00, 'Puertas': 4, 'Combustible': 'Gasolina', 'Disponible': False},
            {'ID': 17, 'Marca': 'Honda', 'Modelo': 'Accord', 'Año': 2020, 'Color': 'Negro', 'Precio': 25000.00, 'Puertas': 4, 'Combustible': 'Híbrido', 'Disponible': False}
        ]
        
        df = pd.DataFrame(automoviles_data)
        df.to_csv(os.path.join(self.base_path, 'automoviles.csv'), index=False)
        print(f"✅ Creados {len(automoviles_data)} automóviles de ejemplo")

    def _crear_motocicletas_ejemplo(self):
        """Crear datos de ejemplo para motocicletas."""
        motocicletas_data = [
            # Motocicletas deportivas
            {'ID': 20, 'Marca': 'Yamaha', 'Modelo': 'MT-07', 'Año': 2022, 'Color': 'Azul', 'Precio': 7500.00, 'Cilindrada': 689, 'Manubrio': 'Deportivo', 'Disponible': True},
            {'ID': 21, 'Marca': 'Honda', 'Modelo': 'CBR600RR', 'Año': 2021, 'Color': 'Rojo', 'Precio': 9500.00, 'Cilindrada': 599, 'Manubrio': 'Deportivo', 'Disponible': True},
            {'ID': 22, 'Marca': 'Kawasaki', 'Modelo': 'Ninja 300', 'Año': 2020, 'Color': 'Verde', 'Precio': 5500.00, 'Cilindrada': 296, 'Manubrio': 'Deportivo', 'Disponible': True},
            {'ID': 23, 'Marca': 'Suzuki', 'Modelo': 'GSX-R750', 'Año': 2019, 'Color': 'Negro', 'Precio': 8500.00, 'Cilindrada': 750, 'Manubrio': 'Deportivo', 'Disponible': True},
            {'ID': 24, 'Marca': 'Ducati', 'Modelo': 'Monster 821', 'Año': 2021, 'Color': 'Rojo', 'Precio': 12000.00, 'Cilindrada': 821, 'Manubrio': 'Deportivo', 'Disponible': True},
            
            # Motocicletas cruiser
            {'ID': 25, 'Marca': 'Harley-Davidson', 'Modelo': 'Street 750', 'Año': 2020, 'Color': 'Negro', 'Precio': 15000.00, 'Cilindrada': 749, 'Manubrio': 'Cruiser', 'Disponible': True},
            {'ID': 26, 'Marca': 'Indian', 'Modelo': 'Scout', 'Año': 2021, 'Color': 'Azul', 'Precio': 18000.00, 'Cilindrada': 1133, 'Manubrio': 'Cruiser', 'Disponible': True},
            {'ID': 27, 'Marca': 'Yamaha', 'Modelo': 'V Star 650', 'Año': 2019, 'Color': 'Plata', 'Precio': 8000.00, 'Cilindrada': 649, 'Manubrio': 'Cruiser', 'Disponible': True},
            
            # Motocicletas de touring
            {'ID': 28, 'Marca': 'BMW', 'Modelo': 'R1250GS', 'Año': 2022, 'Color': 'Blanco', 'Precio': 20000.00, 'Cilindrada': 1254, 'Manubrio': 'Touring', 'Disponible': True},
            {'ID': 29, 'Marca': 'Honda', 'Modelo': 'Gold Wing', 'Año': 2021, 'Color': 'Gris', 'Precio': 25000.00, 'Cilindrada': 1833, 'Manubrio': 'Touring', 'Disponible': True},
            
            # Motocicletas urbanas
            {'ID': 30, 'Marca': 'Honda', 'Modelo': 'PCX 150', 'Año': 2022, 'Color': 'Blanco', 'Precio': 3500.00, 'Cilindrada': 149, 'Manubrio': 'Urbano', 'Disponible': True},
            {'ID': 31, 'Marca': 'Yamaha', 'Modelo': 'NMAX 155', 'Año': 2021, 'Color': 'Azul', 'Precio': 3800.00, 'Cilindrada': 155, 'Manubrio': 'Urbano', 'Disponible': True},
            
            # Algunas vendidas
            {'ID': 32, 'Marca': 'Kawasaki', 'Modelo': 'Z900', 'Año': 2020, 'Color': 'Verde', 'Precio': 10000.00, 'Cilindrada': 948, 'Manubrio': 'Deportivo', 'Disponible': False}
        ]
        
        df = pd.DataFrame(motocicletas_data)
        df.to_csv(os.path.join(self.base_path, 'motocicletas.csv'), index=False)
        print(f"✅ Creadas {len(motocicletas_data)} motocicletas de ejemplo")

    def _crear_camiones_ejemplo(self):
        """Crear datos de ejemplo para camiones."""
        camiones_data = [
            # Camiones ligeros
            {'ID': 40, 'Marca': 'Ford', 'Modelo': 'Transit', 'Año': 2021, 'Color': 'Blanco', 'Precio': 35000.00, 'Carga_kg': 3500, 'Ejes': 2, 'Disponible': True},
            {'ID': 41, 'Marca': 'Mercedes-Benz', 'Modelo': 'Sprinter', 'Año': 2022, 'Color': 'Plata', 'Precio': 40000.00, 'Carga_kg': 5000, 'Ejes': 2, 'Disponible': True},
            {'ID': 42, 'Marca': 'Iveco', 'Modelo': 'Daily', 'Año': 2020, 'Color': 'Blanco', 'Precio': 32000.00, 'Carga_kg': 4000, 'Ejes': 2, 'Disponible': True},
            
            # Camiones medianos
            {'ID': 43, 'Marca': 'Volvo', 'Modelo': 'FM', 'Año': 2019, 'Color': 'Azul', 'Precio': 65000.00, 'Carga_kg': 15000, 'Ejes': 3, 'Disponible': True},
            {'ID': 44, 'Marca': 'Scania', 'Modelo': 'G-Series', 'Año': 2021, 'Color': 'Rojo', 'Precio': 70000.00, 'Carga_kg': 18000, 'Ejes': 3, 'Disponible': True},
            {'ID': 45, 'Marca': 'MAN', 'Modelo': 'TGM', 'Año': 2020, 'Color': 'Verde', 'Precio': 62000.00, 'Carga_kg': 16000, 'Ejes': 3, 'Disponible': True},
            
            # Camiones pesados
            {'ID': 46, 'Marca': 'Volvo', 'Modelo': 'FH', 'Año': 2022, 'Color': 'Blanco', 'Precio': 95000.00, 'Carga_kg': 25000, 'Ejes': 4, 'Disponible': True},
            {'ID': 47, 'Marca': 'Mercedes-Benz', 'Modelo': 'Actros', 'Año': 2021, 'Color': 'Azul', 'Precio': 100000.00, 'Carga_kg': 30000, 'Ejes': 4, 'Disponible': True},
            {'ID': 48, 'Marca': 'Scania', 'Modelo': 'R-Series', 'Año': 2020, 'Color': 'Rojo', 'Precio': 98000.00, 'Carga_kg': 28000, 'Ejes': 4, 'Disponible': True},
            
            # Camiones especializados
            {'ID': 49, 'Marca': 'DAF', 'Modelo': 'XF', 'Año': 2021, 'Color': 'Negro', 'Precio': 105000.00, 'Carga_kg': 32000, 'Ejes': 6, 'Disponible': True},
            {'ID': 50, 'Marca': 'Renault', 'Modelo': 'Premium', 'Año': 2019, 'Color': 'Gris', 'Precio': 85000.00, 'Carga_kg': 24000, 'Ejes': 4, 'Disponible': True},
            
            # Algunos vendidos
            {'ID': 51, 'Marca': 'Volvo', 'Modelo': 'FMX', 'Año': 2018, 'Color': 'Amarillo', 'Precio': 80000.00, 'Carga_kg': 22000, 'Ejes': 4, 'Disponible': False}
        ]
        
        df = pd.DataFrame(camiones_data)
        df.to_csv(os.path.join(self.base_path, 'camiones.csv'), index=False)
        print(f"✅ Creados {len(camiones_data)} camiones de ejemplo")

    def _crear_clientes_auth_ejemplo(self):
        """Crear datos de ejemplo para clientes con autenticación."""
        clientes_auth_data = [
            {'ID': 1001, 'Nombre': 'Juan', 'Apellido': 'Pérez', 'Clave': self.hash_password('1234'), 'Balance': 50000.00},
            {'ID': 1002, 'Nombre': 'María', 'Apellido': 'González', 'Clave': self.hash_password('5678'), 'Balance': 75000.00},
            {'ID': 1003, 'Nombre': 'Carlos', 'Apellido': 'Rodríguez', 'Clave': self.hash_password('9012'), 'Balance': 45000.00},
            {'ID': 1004, 'Nombre': 'Ana', 'Apellido': 'Martínez', 'Clave': self.hash_password('3456'), 'Balance': 60000.00},
            {'ID': 1005, 'Nombre': 'Luis', 'Apellido': 'López', 'Clave': self.hash_password('7890'), 'Balance': 80000.00},
            {'ID': 1006, 'Nombre': 'Carmen', 'Apellido': 'Sánchez', 'Clave': self.hash_password('1111'), 'Balance': 55000.00},
            {'ID': 1007, 'Nombre': 'Roberto', 'Apellido': 'Fernández', 'Clave': self.hash_password('2222'), 'Balance': 70000.00},
            {'ID': 1008, 'Nombre': 'Patricia', 'Apellido': 'Torres', 'Clave': self.hash_password('3333'), 'Balance': 65000.00},
            {'ID': 1009, 'Nombre': 'Diego', 'Apellido': 'Morales', 'Clave': self.hash_password('4444'), 'Balance': 90000.00},
            {'ID': 1010, 'Nombre': 'Elena', 'Apellido': 'Vargas', 'Clave': self.hash_password('5555'), 'Balance': 40000.00}
        ]
        
        df = pd.DataFrame(clientes_auth_data)
        df.to_csv(os.path.join(self.base_path, 'clientes_auth.csv'), index=False)
        print(f"✅ Creados {len(clientes_auth_data)} clientes con autenticación")

    def _crear_empleados_auth_ejemplo(self):
        """Crear datos de ejemplo para empleados con autenticación."""
        empleados_auth_data = [
            {'ID': 2001, 'Nombre': 'Pedro', 'Apellido': 'Silva', 'Clave': self.hash_password('emp1'), 'Puesto': 'Vendedor Senior', 'Salario': 850000},
            {'ID': 2002, 'Nombre': 'Andrea', 'Apellido': 'Herrera', 'Clave': self.hash_password('emp2'), 'Puesto': 'Vendedora', 'Salario': 750000},
            {'ID': 2003, 'Nombre': 'Miguel', 'Apellido': 'Castro', 'Clave': self.hash_password('emp3'), 'Puesto': 'Gerente de Ventas', 'Salario': 1200000},
            {'ID': 2004, 'Nombre': 'Sofía', 'Apellido': 'Mendoza', 'Clave': self.hash_password('emp4'), 'Puesto': 'Asesora Comercial', 'Salario': 700000},
            {'ID': 2005, 'Nombre': 'Raúl', 'Apellido': 'Jiménez', 'Clave': self.hash_password('emp5'), 'Puesto': 'Mecánico', 'Salario': 650000}
        ]
        
        df = pd.DataFrame(empleados_auth_data)
        df.to_csv(os.path.join(self.base_path, 'empleados_auth.csv'), index=False)
        print(f"✅ Creados {len(empleados_auth_data)} empleados con autenticación")

    def _crear_administradores_auth_ejemplo(self):
        """Crear datos de ejemplo para administradores con autenticación."""
        admin_auth_data = [
            {'ID': 3001, 'Nombre': 'Admin', 'Apellido': 'Principal', 'Clave': self.hash_password('admin123')},
            {'ID': 3002, 'Nombre': 'Supervisor', 'Apellido': 'General', 'Clave': self.hash_password('super456')}
        ]
        
        df = pd.DataFrame(admin_auth_data)
        df.to_csv(os.path.join(self.base_path, 'administradores_auth.csv'), index=False)
        print(f"✅ Creados {len(admin_auth_data)} administradores con autenticación")

    def _crear_transacciones_ejemplo(self):
        """Crear datos de ejemplo para transacciones."""
        # Generar algunas transacciones de ejemplo con fechas recientes
        base_date = datetime.now() - timedelta(days=30)
        
        transacciones_data = [
            {
                'ID_Transaccion': 1,
                'Fecha': (base_date + timedelta(days=1)).strftime('%Y-%m-%d %H:%M:%S'),
                'Tipo': 'venta',
                'ID_Vehiculo': 1,
                'Tipo_Vehiculo': 'automoviles',
                'ID_Cliente': 1001,
                'ID_Empleado': 2001,
                'Monto': 15000.00,
                'Comision_Empleado': 750.00
            },
            {
                'ID_Transaccion': 2,
                'Fecha': (base_date + timedelta(days=5)).strftime('%Y-%m-%d %H:%M:%S'),
                'Tipo': 'venta',
                'ID_Vehiculo': 20,
                'Tipo_Vehiculo': 'motocicletas',
                'ID_Cliente': 1002,
                'ID_Empleado': 2002,
                'Monto': 7500.00,
                'Comision_Empleado': 375.00
            },
            {
                'ID_Transaccion': 3,
                'Fecha': (base_date + timedelta(days=10)).strftime('%Y-%m-%d %H:%M:%S'),
                'Tipo': 'venta',
                'ID_Vehiculo': 40,
                'Tipo_Vehiculo': 'camiones',
                'ID_Cliente': 1009,
                'ID_Empleado': 2003,
                'Monto': 35000.00,
                'Comision_Empleado': 1750.00
            },
            {
                'ID_Transaccion': 4,
                'Fecha': (base_date + timedelta(days=15)).strftime('%Y-%m-%d %H:%M:%S'),
                'Tipo': 'compra',
                'ID_Vehiculo': 2,
                'Tipo_Vehiculo': 'automoviles',
                'ID_Cliente': 1003,
                'ID_Empleado': '',
                'Monto': 17000.00,
                'Comision_Empleado': 0.00
            },
            {
                'ID_Transaccion': 5,
                'Fecha': (base_date + timedelta(days=20)).strftime('%Y-%m-%d %H:%M:%S'),
                'Tipo': 'venta',
                'ID_Vehiculo': 21,
                'Tipo_Vehiculo': 'motocicletas',
                'ID_Cliente': 1004,
                'ID_Empleado': 2001,
                'Monto': 9500.00,
                'Comision_Empleado': 475.00
            }
        ]
        
        df = pd.DataFrame(transacciones_data)
        df.to_csv(os.path.join(self.base_path, 'transacciones.csv'), index=False)
        print(f"✅ Creadas {len(transacciones_data)} transacciones de ejemplo")

    def generar_reporte_inventario(self):
        """Generar reporte completo del inventario."""
        print("\n📊 REPORTE DE INVENTARIO")
        print("=" * 50)
        
        total_vehiculos = 0
        total_disponibles = 0
        total_vendidos = 0
        valor_total = 0
        
        for tipo_vehiculo in ['automoviles', 'motocicletas', 'camiones']:
            archivo = os.path.join(self.base_path, f'{tipo_vehiculo}.csv')
            
            if os.path.exists(archivo):
                df = pd.read_csv(archivo)
                disponibles = len(df[df['Disponible'] == True]) if 'Disponible' in df.columns else len(df)
                vendidos = len(df[df['Disponible'] == False]) if 'Disponible' in df.columns else 0
                valor_tipo = df[df['Disponible'] == True]['Precio'].sum() if 'Disponible' in df.columns else df['Precio'].sum()
                
                print(f"\n{tipo_vehiculo.upper()}:")
                print(f"  Total: {len(df)}")
                print(f"  Disponibles: {disponibles}")
                print(f"  Vendidos: {vendidos}")
                print(f"  Valor inventario disponible: ${valor_tipo:,.2f}")
                
                total_vehiculos += len(df)
                total_disponibles += disponibles
                total_vendidos += vendidos
                valor_total += valor_tipo
            else:
                print(f"\n{tipo_vehiculo.upper()}: Archivo no encontrado")
        
        print(f"\n{'='*50}")
        print(f"RESUMEN TOTAL:")
        print(f"  Total vehículos: {total_vehiculos}")
        print(f"  Disponibles: {total_disponibles}")
        print(f"  Vendidos: {total_vendidos}")
        print(f"  Valor total inventario: ${valor_total:,.2f}")
        print(f"{'='*50}")

    def generar_reporte_transacciones(self):
        """Generar reporte completo de transacciones."""
        archivo_transacciones = os.path.join(self.base_path, 'transacciones.csv')
        
        if not os.path.exists(archivo_transacciones):
            print("❌ No se encontró archivo de transacciones.")
            return
        
        df_transacciones = pd.read_csv(archivo_transacciones)
        
        if df_transacciones.empty:
            print("📊 No hay transacciones registradas.")
            return
        
        print("\n💰 REPORTE DE TRANSACCIONES")
        print("=" * 60)
        
        total_transacciones = len(df_transacciones)
        monto_total = df_transacciones['Monto'].sum()
        transaccion_promedio = df_transacciones['Monto'].mean()
        
        print(f"Total de transacciones: {total_transacciones}")
        print(f"Monto total: ${monto_total:,.2f}")
        print(f"Transacción promedio: ${transaccion_promedio:,.2f}")
        
        # Transacciones por tipo
        print(f"\nTransacciones por tipo:")
        transacciones_por_tipo = df_transacciones.groupby('Tipo').agg({
            'ID_Transaccion': 'count',
            'Monto': 'sum'
        })
        
        for tipo, data in transacciones_por_tipo.iterrows():
            print(f"  {tipo.title()}: {data['ID_Transaccion']} transacciones, ${data['Monto']:,.2f}")
        
        # Transacciones por tipo de vehículo
        print(f"\nTransacciones por tipo de vehículo:")
        transacciones_por_vehiculo = df_transacciones.groupby('Tipo_Vehiculo').agg({
            'ID_Transaccion': 'count',
            'Monto': 'sum'
        })
        
        for vehiculo, data in transacciones_por_vehiculo.iterrows():
            print(f"  {vehiculo.title()}: {data['ID_Transaccion']} transacciones, ${data['Monto']:,.2f}")
        
        # Comisiones totales de empleados
        comisiones_totales = df_transacciones['Comision_Empleado'].sum()
        print(f"\nTotal comisiones pagadas: ${comisiones_totales:,.2f}")
        
        print("=" * 60)

    def generar_reporte_usuarios(self):
        """Generar reporte de usuarios registrados."""
        print("\n👥 REPORTE DE USUARIOS")
        print("=" * 50)
        
        # Reporte de clientes
        try:
            df_clientes = pd.read_csv(os.path.join(self.base_path, 'clientes_auth.csv'))
            total_clientes = len(df_clientes)
            balance_total_clientes = df_clientes['Balance'].sum()
            balance_promedio = df_clientes['Balance'].mean()
            
            print(f"\n📋 CLIENTES:")
            print(f"  Total clientes registrados: {total_clientes}")
            print(f"  Balance total en el sistema: ${balance_total_clientes:,.2f}")
            print(f"  Balance promedio por cliente: ${balance_promedio:,.2f}")
            
            # Top 3 clientes con mayor balance
            top_clientes = df_clientes.nlargest(3, 'Balance')
            print(f"  Top 3 clientes con mayor balance:")
            for _, cliente in top_clientes.iterrows():
                print(f"    - {cliente['Nombre']} {cliente['Apellido']}: ${cliente['Balance']:,.2f}")
                
        except FileNotFoundError:
            print("❌ No se encontró archivo de clientes.")
        
        # Reporte de empleados
        try:
            df_empleados = pd.read_csv(os.path.join(self.base_path, 'empleados_auth.csv'))
            total_empleados = len(df_empleados)
            salario_total = df_empleados['Salario'].sum()
            salario_promedio = df_empleados['Salario'].mean()
            
            print(f"\n👨‍💼 EMPLEADOS:")
            print(f"  Total empleados registrados: {total_empleados}")
            print(f"  Nómina total mensual: ${salario_total:,.2f}")
            print(f"  Salario promedio: ${salario_promedio:,.2f}")
            
            # Empleados por puesto
            puestos = df_empleados['Puesto'].value_counts()
            print(f"  Empleados por puesto:")
            for puesto, cantidad in puestos.items():
                print(f"    - {puesto}: {cantidad}")
                
        except FileNotFoundError:
            print("❌ No se encontró archivo de empleados.")
        
        # Reporte de administradores
        try:
            df_admins = pd.read_csv(os.path.join(self.base_path, 'administradores_auth.csv'))
            total_admins = len(df_admins)
            
            print(f"\n👑 ADMINISTRADORES:")
            print(f"  Total administradores registrados: {total_admins}")
            
        except FileNotFoundError:
            print("❌ No se encontró archivo de administradores.")
        
        print("=" * 50)

    def backup_datos(self, directorio_backup: str = None):
        """Crear backup de todos los datos."""
        if directorio_backup is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            directorio_backup = f"backup_{timestamp}"
        
        # Crear directorio de backup
        backup_path = os.path.join(self.base_path, directorio_backup)
        os.makedirs(backup_path, exist_ok=True)
        
        archivos_respaldados = 0
        
        for archivo in self.csv_files.values():
            archivo_origen = os.path.join(self.base_path, archivo)
            if os.path.exists(archivo_origen):
                archivo_destino = os.path.join(backup_path, archivo)
                shutil.copy2(archivo_origen, archivo_destino)
                archivos_respaldados += 1
        
        print(f"✅ Backup creado: {archivos_respaldados} archivos respaldados en {backup_path}")
        return backup_path

    def restaurar_backup(self, directorio_backup: str):
        """Restaurar datos desde un backup."""
        backup_path = os.path.join(self.base_path, directorio_backup)
        
        if not os.path.exists(backup_path):
            print(f"❌ Directorio de backup no encontrado: {backup_path}")
            return False
        
        archivos_restaurados = 0
        
        for archivo in self.csv_files.values():
            archivo_backup = os.path.join(backup_path, archivo)
            if os.path.exists(archivo_backup):
                archivo_destino = os.path.join(self.base_path, archivo)
                shutil.copy2(archivo_backup, archivo_destino)
                archivos_restaurados += 1
        
        print(f"✅ Restauración completada: {archivos_restaurados} archivos restaurados")
        return True

    def limpiar_datos(self):
        """Limpiar todos los archivos de datos."""
        respuesta = input("⚠️  ¿Está seguro de que desea eliminar todos los datos? (escriba 'CONFIRMAR'): ")
        
        if respuesta != 'CONFIRMAR':
            print("❌ Operación cancelada.")
            return False
        
        archivos_eliminados = 0
        
        for archivo in self.csv_files.values():
            archivo_path = os.path.join(self.base_path, archivo)
            if os.path.exists(archivo_path):
                os.remove(archivo_path)
                archivos_eliminados += 1
        
        print(f"✅ {archivos_eliminados} archivos eliminados.")
        return True

    def verificar_integridad(self):
        """Verificar la integridad de los archivos de datos."""
        print("\n🔍 VERIFICACIÓN DE INTEGRIDAD")
        print("=" * 50)
        
        errores = 0
        
        for tipo, archivo in self.csv_files.items():
            archivo_path = os.path.join(self.base_path, archivo)
            
            if not os.path.exists(archivo_path):
                print(f"❌ {archivo}: Archivo no encontrado")
                errores += 1
                continue
            
            try:
                df = pd.read_csv(archivo_path)
                
                if df.empty:
                    print(f"⚠️  {archivo}: Archivo vacío")
                    continue
                
                # Verificaciones específicas
                if tipo in ['automoviles', 'motocicletas', 'camiones']:
                    if 'ID' not in df.columns:
                        print(f"❌ {archivo}: Falta columna ID")
                        errores += 1
                    elif df['ID'].duplicated().any():
                        print(f"❌ {archivo}: IDs duplicados encontrados")
                        errores += 1
                    
                    if 'Precio' in df.columns and (df['Precio'] <= 0).any():
                        print(f"⚠️  {archivo}: Precios inválidos encontrados")
                
                elif tipo in ['clientes_auth', 'empleados_auth', 'administradores_auth']:
                    if 'ID' not in df.columns:
                        print(f"❌ {archivo}: Falta columna ID")
                        errores += 1
                    elif df['ID'].duplicated().any():
                        print(f"❌ {archivo}: IDs duplicados encontrados")
                        errores += 1
                    
                    if 'Clave' not in df.columns:
                        print(f"❌ {archivo}: Falta columna Clave")
                        errores += 1
                    elif df['Clave'].isna().any():
                        print(f"❌ {archivo}: Claves vacías encontradas")
                        errores += 1
                
                elif tipo == 'transacciones':
                    if 'ID_Transaccion' not in df.columns:
                        print(f"❌ {archivo}: Falta columna ID_Transaccion")
                        errores += 1
                    
                    if 'Monto' in df.columns and (df['Monto'] <= 0).any():
                        print(f"⚠️  {archivo}: Montos inválidos encontrados")
                
                print(f"✅ {archivo}: OK ({len(df)} registros)")
                
            except Exception as e:
                print(f"❌ {archivo}: Error al leer - {e}")
                errores += 1
        
        if errores == 0:
            print(f"\n✅ Verificación completada: Todos los archivos están íntegros")
        else:
            print(f"\n⚠️  Verificación completada: {errores} errores encontrados")
        
        return errores == 0

    def mostrar_credenciales_ejemplo(self):
        """Mostrar las credenciales de ejemplo para testing."""
        print("\n🔑 CREDENCIALES DE EJEMPLO")
        print("=" * 60)
        
        print("👤 CLIENTES:")
        print("  ID: 1001, Nombre: Juan, Contraseña: 1234")
        print("  ID: 1002, Nombre: María, Contraseña: 5678")
        print("  ID: 1003, Nombre: Carlos, Contraseña: 9012")
        
        print("\n👨‍💼 EMPLEADOS:")
        print("  ID: 2001, Nombre: Pedro, Contraseña: emp1")
        print("  ID: 2002, Nombre: Andrea, Contraseña: emp2")
        print("  ID: 2003, Nombre: Miguel, Contraseña: emp3")
        
        print("\n👑 ADMINISTRADORES:")
        print("  ID: 3001, Nombre: Admin, Contraseña: admin123")
        print("  ID: 3002, Nombre: Supervisor, Contraseña: super456")
        
        print("=" * 60)


def main():
    """Función principal para ejecutar utilidades desde línea de comandos."""
    parser = argparse.ArgumentParser(description='Utilidades del Sistema ChileAutos')
    parser.add_argument('--init', action='store_true', help='Inicializar datos de ejemplo')
    parser.add_argument('--force', action='store_true', help='Forzar sobrescritura de archivos')
    parser.add_argument('--inventario', action='store_true', help='Generar reporte de inventario')
    parser.add_argument('--transacciones', action='store_true', help='Generar reporte de transacciones')
    parser.add_argument('--usuarios', action='store_true', help='Generar reporte de usuarios')
    parser.add_argument('--credenciales', action='store_true', help='Mostrar credenciales de ejemplo')
    parser.add_argument('--backup', type=str, help='Crear backup en directorio especificado')
    parser.add_argument('--restore', type=str, help='Restaurar desde directorio de backup')
    parser.add_argument('--verify', action='store_true', help='Verificar integridad de datos')
    parser.add_argument('--clean', action='store_true', help='Limpiar todos los datos')
    parser.add_argument('--path', type=str, default='.', help='Directorio base (default: .)')
    
    args = parser.parse_args()
    
    utils = SistemaUtils(args.path)
    
    if args.init:
        utils.inicializar_datos_ejemplo(forzar=args.force)
    elif args.inventario:
        utils.generar_reporte_inventario()
    elif args.transacciones:
        utils.generar_reporte_transacciones()
    elif args.usuarios:
        utils.generar_reporte_usuarios()
    elif args.credenciales:
        utils.mostrar_credenciales_ejemplo()
    elif args.backup:
        utils.backup_datos(args.backup)
    elif args.restore:
        utils.restaurar_backup(args.restore)
    elif args.verify:
        utils.verificar_integridad()
    elif args.clean:
        utils.limpiar_datos()
    else:
        # Menú interactivo mejorado
        print("🚗 Utilidades del Sistema ChileAutos")
        print("=" * 40)
        print("1. Inicializar datos de ejemplo")
        print("2. Generar reporte de inventario")
        print("3. Generar reporte de transacciones")
        print("4. Generar reporte de usuarios")
        print("5. Mostrar credenciales de ejemplo")
        print("6. Crear backup de datos")
        print("7. Verificar integridad de datos")
        print("8. Limpiar todos los datos")
        print("0. Salir")
        print("=" * 40)
        
        while True:
            try:
                opcion = input("\nSeleccione una opción: ").strip()
                
                if opcion == '0':
                    print("👋 ¡Hasta luego!")
                    break
                elif opcion == '1':
                    utils.inicializar_datos_ejemplo()
                elif opcion == '2':
                    utils.generar_reporte_inventario()
                elif opcion == '3':
                    utils.generar_reporte_transacciones()
                elif opcion == '4':
                    utils.generar_reporte_usuarios()
                elif opcion == '5':
                    utils.mostrar_credenciales_ejemplo()
                elif opcion == '6':
                    directorio = input("Nombre del directorio de backup (Enter para automático): ").strip()
                    utils.backup_datos(directorio if directorio else None)
                elif opcion == '7':
                    utils.verificar_integridad()
                elif opcion == '8':
                    utils.limpiar_datos()
                else:
                    print("❌ Opción no válida. Intente nuevamente.")
                    
            except KeyboardInterrupt:
                print("\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")


if __name__ == '__main__':
    main()