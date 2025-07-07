#!/usr/bin/env python3
"""
Script de prueba para verificar la inicialización de datos
"""

import sys
import os

# Agregar el directorio raíz al path para importaciones
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data.data_manager import DataManager

def main():
    """Función principal de prueba"""
    print("Iniciando prueba de datos...")
    
    # Crear gestor de datos
    data_manager = DataManager()
    
    # Inicializar datos
    print("Inicializando datos...")
    data_manager.initialize_data()
    
    # Verificar datos
    concesionaria = data_manager.get_concesionaria()
    
    print(f"Clientes: {len(concesionaria.clientes)}")
    print(f"Empleados: {len(concesionaria.empleados)}")
    print(f"Administradores: {len(concesionaria.administradores)}")
    print(f"Vehículos: {len(concesionaria.vehiculos)}")
    
    # Mostrar algunos datos
    print("\nClientes:")
    for cliente in concesionaria.clientes.values():
        print(f"  {cliente.id_persona}: {cliente.nombre_completo}")
    
    print("\nEmpleados:")
    for empleado in concesionaria.empleados.values():
        print(f"  {empleado.id_persona}: {empleado.nombre_completo} - {empleado.cargo}")
    
    print("\nAdministradores:")
    for admin in concesionaria.administradores.values():
        print(f"  {admin.id_persona}: {admin.nombre_completo}")
    
    print("\nVehículos:")
    for vehiculo in concesionaria.vehiculos.values():
        print(f"  {vehiculo.id_vehiculo}: {vehiculo.descripcion_completa} - {vehiculo.get_tipo_vehiculo()}")
    
    print("\nPrueba completada.")

if __name__ == "__main__":
    main() 