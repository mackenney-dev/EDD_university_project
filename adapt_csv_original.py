#!/usr/bin/env python3
"""
Script para adaptar los CSV masivos a la estructura original del sistema
Solo modifica los CSV, no cambia la aplicación
"""

import sys
import os
import csv
import random
from datetime import datetime, timedelta

# Agregar el directorio raíz al path para importaciones
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.vehiculo import Automovil, Motocicleta, Camion
from models.transaccion import Transaccion
from models.persona import Cliente, Empleado, Administrador

def crear_usuarios_originales():
    """Crear usuarios con la estructura original del sistema"""
    usuarios = []
    
    # Clientes (solo campos básicos)
    clientes = [
        Cliente("1001", "Juan", "Pérez", "juan.perez@email.com", "+56912345678", "Av. Providencia 123"),
        Cliente("1002", "María", "González", "maria.gonzalez@email.com", "+56987654321", "Av. Las Condes 456"),
        Cliente("1003", "Carlos", "Rodríguez", "carlos.rodriguez@email.com", "+56911223344", "Av. Vitacura 789")
    ]
    usuarios.extend(clientes)
    
    # Empleados (solo campos básicos)
    empleados = [
        Empleado("2001", "Ana", "Martínez", "ana.martinez@chileautos.cl", "+56999887766", "Vendedor Senior"),
        Empleado("2002", "Luis", "Fernández", "luis.fernandez@chileautos.cl", "+56988776655", "Vendedor"),
        Empleado("2003", "Patricia", "Silva", "patricia.silva@chileautos.cl", "+56977665544", "Vendedor")
    ]
    usuarios.extend(empleados)
    
    # Administrador (solo campos básicos)
    admin = Administrador("3001", "Roberto", "Mendoza", "roberto.mendoza@chileautos.cl", "+56966554433", "completo")
    usuarios.append(admin)
    
    return usuarios

def generar_vehiculos_originales(cantidad_autos=10000, cantidad_motos=10000, cantidad_camiones=10000):
    """Generar vehículos con la estructura original del sistema"""
    vehiculos = []
    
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
        vehiculos.append(auto)
    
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
        vehiculos.append(moto)
    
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
        vehiculos.append(camion)
    
    return vehiculos

def generar_transacciones_originales(vehiculos, usuarios, cantidad=500):
    """Generar transacciones con la estructura original del sistema y marcar solo esos vehículos como vendidos"""
    transacciones = []
    clientes = [u for u in usuarios if isinstance(u, Cliente)]
    empleados = [u for u in usuarios if isinstance(u, Empleado)]
    vehiculos_para_vender = vehiculos[:cantidad]
    print(f"Generando {cantidad} transacciones...")
    for i, vehiculo in enumerate(vehiculos_para_vender):
        cliente = random.choice(clientes)
        empleado = random.choice(empleados)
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
            id_cliente=cliente.id_persona,
            id_empleado=empleado.id_persona,
            monto=monto,
            comision=comision
        )
        transacciones.append(transaccion)
        # Marcar este vehículo como vendido
        vehiculo.estado = "vendido"
    # El resto de vehículos queda como disponible
    for vehiculo in vehiculos[cantidad:]:
        vehiculo.estado = "disponible"
    return transacciones

def guardar_csv_usuarios(usuarios, file_path):
    """Guardar usuarios en CSV con estructura original"""
    try:
        with open(file_path, 'w', newline='', encoding='utf-8') as file:
            # Obtener todos los campos posibles de todos los usuarios
            all_fields = set()
            for usuario in usuarios:
                all_fields.update(usuario.to_dict().keys())
            
            # Ordenar campos para consistencia
            fieldnames = sorted(list(all_fields))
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
        
        print(f"✅ Usuarios guardados en {file_path}")
        
    except Exception as e:
        print(f"❌ Error guardando usuarios: {e}")

def guardar_csv_vehiculos(vehiculos, file_path):
    """Guardar vehículos en CSV con estructura original"""
    try:
        with open(file_path, 'w', newline='', encoding='utf-8') as file:
            # Obtener todos los campos posibles de todos los vehículos
            all_fields = set()
            for vehiculo in vehiculos:
                all_fields.update(vehiculo.to_dict().keys())
            
            # Ordenar campos para consistencia
            fieldnames = sorted(list(all_fields))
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
        
        print(f"✅ Vehículos guardados en {file_path}")
        
    except Exception as e:
        print(f"❌ Error guardando vehículos: {e}")

def guardar_csv_transacciones(transacciones, file_path):
    """Guardar transacciones en CSV con estructura original"""
    try:
        with open(file_path, 'w', newline='', encoding='utf-8') as file:
            if not transacciones:
                return
            
            # Obtener campos de la primera transacción
            fieldnames = list(transacciones[0].to_dict().keys())
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            
            # Escribir datos
            for transaccion in transacciones:
                writer.writerow(transaccion.to_dict())
        
        print(f"✅ Transacciones guardadas en {file_path}")
        
    except Exception as e:
        print(f"❌ Error guardando transacciones: {e}")

def main():
    """Función principal para adaptar los CSV"""
    print("🔧 Adaptando CSV a la estructura original del sistema...")
    print("=" * 60)
    
    # Asegurar directorio de datos
    data_dir = "data"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
    
    # Crear usuarios
    print("👥 Creando usuarios...")
    usuarios = crear_usuarios_originales()
    
    # Generar vehículos
    print("🚗 Generando vehículos...")
    vehiculos = generar_vehiculos_originales()
    
    # Generar transacciones
    print("💰 Generando transacciones...")
    transacciones = generar_transacciones_originales(vehiculos, usuarios)
    
    # Guardar CSV
    print("💾 Guardando CSV...")
    guardar_csv_usuarios(usuarios, os.path.join(data_dir, "users.csv"))
    guardar_csv_vehiculos(vehiculos, os.path.join(data_dir, "vehicles.csv"))
    guardar_csv_transacciones(transacciones, os.path.join(data_dir, "transactions.csv"))
    
    # Resumen
    print("\n📊 Resumen de datos generados:")
    print(f"   Clientes: {len([u for u in usuarios if isinstance(u, Cliente)])}")
    print(f"   Empleados: {len([u for u in usuarios if isinstance(u, Empleado)])}")
    print(f"   Administradores: {len([u for u in usuarios if isinstance(u, Administrador)])}")
    print(f"   Vehículos: {len(vehiculos)}")
    print(f"   Transacciones: {len(transacciones)}")
    
    print("\n✅ CSV adaptados exitosamente!")
    print("🎯 Ahora puedes ejecutar main_compact.py sin problemas.")

if __name__ == "__main__":
    main() 