#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Verificación del Sistema ChileAutos
===========================================

Verifica que todas las dependencias y componentes estén funcionando correctamente.
"""

import sys
import os

def check_python_version():
    """Verificar versión de Python"""
    version = sys.version_info
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("⚠️ Se recomienda Python 3.8 o superior")
        return False
    return True

def check_dependencies():
    """Verificar dependencias"""
    deps_status = {}
    
    # tkinter (incluido con Python)
    try:
        import tkinter
        deps_status['tkinter'] = "✓ Disponible"
    except ImportError:
        deps_status['tkinter'] = "❌ No disponible - Instalar python3-tkinter"
    
    # pandas (obligatorio)
    try:
        import pandas
        deps_status['pandas'] = f"✓ Disponible (v{pandas.__version__})"
    except ImportError:
        deps_status['pandas'] = "❌ No disponible - pip install pandas"
    
    # matplotlib (opcional)
    try:
        import matplotlib
        deps_status['matplotlib'] = f"✓ Disponible (v{matplotlib.__version__})"
    except ImportError:
        deps_status['matplotlib'] = "⚠️ No disponible - pip install matplotlib (opcional para gráficos)"
    
    # hashlib (incluido con Python)
    try:
        import hashlib
        deps_status['hashlib'] = "✓ Disponible"
    except ImportError:
        deps_status['hashlib'] = "❌ No disponible (error crítico)"
    
    return deps_status

def check_files():
    """Verificar archivos del sistema"""
    required_files = [
        'main.py',
        'admin_modules.py', 
        'utils.py',
        'models/__init__.py',
        'models/cliente.py',
        'models/empleado.py',
        'models/vehiculo.py',
        'models/automovil.py',
        'models/motocicleta.py',
        'models/camion.py'
    ]
    
    files_status = {}
    
    for file in required_files:
        if os.path.exists(file):
            files_status[file] = "✓ Existe"
        else:
            files_status[file] = "❌ Falta"
    
    return files_status

def test_csv_creation():
    """Probar creación de archivos CSV"""
    try:
        from utils import SistemaUtils
        utils = SistemaUtils()
        utils.inicializar_datos_ejemplo(forzar=True)
        return "✓ CSV creados exitosamente"
    except Exception as e:
        return f"❌ Error: {e}"

def main():
    """Función principal de verificación"""
    print("🚗 Verificación del Sistema ChileAutos")
    print("=" * 50)
    
    # Verificar Python
    print("\n1. Versión de Python:")
    python_ok = check_python_version()
    
    # Verificar dependencias
    print("\n2. Dependencias:")
    deps = check_dependencies()
    for dep, status in deps.items():
        print(f"   {dep}: {status}")
    
    # Verificar archivos
    print("\n3. Archivos del sistema:")
    files = check_files()
    missing_files = []
    for file, status in files.items():
        print(f"   {file}: {status}")
        if "❌" in status:
            missing_files.append(file)
    
    # Probar creación de CSV
    print("\n4. Inicialización de datos:")
    csv_status = test_csv_creation()
    print(f"   {csv_status}")
    
    # Resumen
    print("\n" + "=" * 50)
    print("RESUMEN:")
    
    critical_missing = any("❌" in status for status in deps.values() if "opcional" not in status)
    
    if python_ok and not critical_missing and not missing_files and "✓" in csv_status:
        print("✅ Sistema listo para usar!")
        print("\nPara ejecutar:")
        print("   python main.py")
    else:
        print("⚠️ Se encontraron problemas:")
        
        if not python_ok:
            print("   - Actualizar Python a versión 3.8+")
        
        if critical_missing:
            print("   - Instalar dependencias faltantes:")
            if "❌" in deps.get('pandas', ''):
                print("     pip install pandas")
            if "❌" in deps.get('tkinter', ''):
                print("     sudo apt-get install python3-tkinter (Linux)")
        
        if missing_files:
            print("   - Archivos faltantes:")
            for file in missing_files:
                print(f"     {file}")
        
        if "❌" in csv_status:
            print("   - Error en inicialización de datos")
    
    print("\nPara más información, consulte INSTALL.md")

if __name__ == "__main__":
    main()