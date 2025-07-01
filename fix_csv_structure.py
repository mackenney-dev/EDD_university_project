#!/usr/bin/env python3
"""
Script para corregir la estructura de los CSV y regenerar datos compatibles
"""

import sys
import os
import csv
import random
from datetime import datetime, timedelta

# Agregar el directorio raíz al path para importaciones
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data.data_manager import DataManager
from models.vehiculo import Automovil, Motocicleta, Camion
from models.transaccion import Transaccion
from models.persona import Cliente, Empleado, Administrador

def crear_usuarios_ejemplo(concesionaria):
    """Crear usuarios de ejemplo con estructura correcta"""
    # Clientes
    clientes_ejemplo = [
        Cliente("1001", "Juan", "Pérez", "juan.perez@email.com", "+56912345678", "Av. Providencia 123"),
        Cliente("1002", "María", "González", "maria.gonzalez@email.com", "+56987654321", "Av. Las Condes 456"),
        Cliente("1003", "Carlos", "Rodríguez", "carlos.rodriguez@email.com", "+56911223344", "Av. Vitacura 789")
    ]
    for cliente in clientes_ejemplo:
        concesionaria.agregar_cliente(cliente)
    
    # Empleados
    empleados_ejemplo = [
        Empleado("2001", "Ana", "Martínez", "ana.martinez@chileautos.cl", "+56999887766", "Vendedor Senior"),
        Empleado("2002", "Luis", "Fernández", "luis.fernandez@chileautos.cl", "+56988776655", "Vendedor"),
        Empleado("2003", "Patricia", "Silva", "patricia.silva@chileautos.cl", "+56977665544", "Vendedor")
    ]
    for empleado in empleados_ejemplo:
        concesionaria.agregar_empleado(empleado)
    
    # Administrador
    admin_ejemplo = Administrador("3001", "Roberto", "Mendoza", "roberto.mendoza@chileautos.cl", "+56966554433", "completo")
    concesionaria.agregar_administrador(admin_ejemplo)

def generar_vehiculos_compatibles(concesionaria, cantidad_autos=10000, cantidad_motos=10000, cantidad_camiones=10000):
    """Generar vehículos con estructura compatible"""
    marcas_autos = ["Toyota", "Honda", "Nissan", "Ford", "Chevrolet", "Mazda", "Hyundai", "Kia", "Volkswagen", "Peugeot"]
    modelos_autos = ["Corolla", "Civic", "Sentra", "Focus", "Cruze", "Mazda3", "Elantra", "Rio", "Golf", "208"]
    colores = ["Blanco", "Negro", "Gris", "Rojo", "Azul", "Verde", "Amarillo", "Plateado"]
    combustibles = ["gasolina", "diesel", "híbrido", "eléctrico"]
    puertas = [2, 4, 5]
    anios = list(range(2015, 2024))

    marcas_motos = ["Yamaha", "Honda", "Suzuki", "Kawasaki", "BMW", "Ducati", "KTM", "Triumph"]
    modelos_motos = ["YZF-R3", "CBR 600RR", "GSX-R750", "Ninja 400", "F 900 R", "Monster 821", "Duke 390", "Street Triple"]
    cilindradas = [125, 250, 321, 399, 500, 600, 750, 900, 1000]

    marcas_camiones = ["Volvo", "Scania", "Mercedes", "MAN", "Iveco", "DAF", "Renault", "Isuzu"]
    modelos_camiones = ["FH16", "R500", "Actros", "TGX", "Stralis", "XF", "T", "F-Series"]
    cargas = [5000, 10000, 15000, 20000, 25000, 30000]
    ejes = [2, 3, 4]

    print("Generando automóviles...")
    for i in range(1, cantidad_autos+1):
        marca = random.choice(marcas_autos)
        modelo = random.choice(modelos_autos)
        color = random.choice(colores)
        anio = random.choice(anios)
        precio = random.randint(7000000, 35000000)
        n_puertas = random.choice(puertas)
        combustible = random.choice(combustibles)
        id_vehiculo = f"A{i:05d}"
        auto = Automovil(id_vehiculo, marca, modelo, anio, color, precio, n_puertas, combustible)
        concesionaria.agregar_vehiculo(auto)
    
    print("Generando motocicletas...")
    for i in range(1, cantidad_motos+1):
        marca = random.choice(marcas_motos)
        modelo = random.choice(modelos_motos)
        color = random.choice(colores)
        anio = random.choice(anios)
        precio = random.randint(2000000, 15000000)
        cilindrada = random.choice(cilindradas)
        id_vehiculo = f"M{i:05d}"
        moto = Motocicleta(id_vehiculo, marca, modelo, anio, color, precio, cilindrada)
        concesionaria.agregar_vehiculo(moto)
    
    print("Generando camiones...")
    for i in range(1, cantidad_camiones+1):
        marca = random.choice(marcas_camiones)
        modelo = random.choice(modelos_camiones)
        color = random.choice(colores)
        anio = random.choice(anios)
        precio = random.randint(20000000, 80000000)
        carga = random.choice(cargas)
        eje = random.choice(ejes)
        id_vehiculo = f"C{i:05d}"
        camion = Camion(id_vehiculo, marca, modelo, anio, color, precio, carga, eje)
        concesionaria.agregar_vehiculo(camion)

def generar_transacciones_compatibles(concesionaria, cantidad=500):
    """Generar transacciones con estructura compatible"""
    clientes = list(concesionaria.clientes.keys())
    empleados = list(concesionaria.empleados.keys())
    vehiculos_disponibles = [v for v in concesionaria.vehiculos.values() if v.estado == "disponible"]
    
    if len(vehiculos_disponibles) < cantidad:
        cantidad = len(vehiculos_disponibles)
    
    random.shuffle(vehiculos_disponibles)
    
    print(f"Generando {cantidad} transacciones...")
    for i in range(cantidad):
        vehiculo = vehiculos_disponibles[i]
        id_cliente = random.choice(clientes)
        id_empleado = random.choice(empleados)
        fecha = datetime.now() - timedelta(days=random.randint(0, 365))
        tipo_vehiculo = vehiculo.get_tipo_vehiculo()
        monto = vehiculo.precio
        comision = monto * 0.05
        
        transaccion = Transaccion(
            id_transaccion=f"TXN{i:05d}",
            fecha=fecha,
            tipo="compra",
            id_vehiculo=vehiculo.id_vehiculo,
            tipo_vehiculo=tipo_vehiculo,
            id_cliente=id_cliente,
            id_empleado=id_empleado,
            monto=monto,
            comision=comision
        )
        concesionaria.agregar_transaccion(transaccion)

def main():
    """Función principal para regenerar los CSV"""
    print("🔧 Regenerando CSV con estructura compatible...")
    print("=" * 60)
    
    # Crear gestor de datos
    data_manager = DataManager()
    concesionaria = data_manager.get_concesionaria()
    
    # Limpiar todos los datos
    print("🧹 Limpiando datos existentes...")
    concesionaria.vehiculos.clear()
    concesionaria.transacciones.clear()
    concesionaria.clientes.clear()
    concesionaria.empleados.clear()
    concesionaria.administradores.clear()
    
    # Crear usuarios de ejemplo
    print("👥 Creando usuarios de ejemplo...")
    crear_usuarios_ejemplo(concesionaria)
    
    # Generar vehículos
    print("🚗 Generando vehículos...")
    generar_vehiculos_compatibles(concesionaria)
    
    # Generar transacciones
    print("💰 Generando transacciones...")
    generar_transacciones_compatibles(concesionaria)
    
    # Guardar datos
    print("💾 Guardando datos en CSV...")
    data_manager.save_all_data()
    
    # Verificar datos
    print("\n📊 Resumen de datos generados:")
    print(f"   Clientes: {len(concesionaria.clientes)}")
    print(f"   Empleados: {len(concesionaria.empleados)}")
    print(f"   Administradores: {len(concesionaria.administradores)}")
    print(f"   Vehículos: {len(concesionaria.vehiculos)}")
    print(f"   Transacciones: {len(concesionaria.transacciones)}")
    
    print("\n✅ CSV regenerados exitosamente!")
    print("🎯 Ahora puedes ejecutar la aplicación sin problemas.")

if __name__ == "__main__":
    main() 