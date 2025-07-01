#!/usr/bin/env python3
"""
Script de inicio para ChileAutos
Ejecuta la aplicación principal con manejo de errores
"""

import sys
import os
import traceback

def main():
    """Función principal que ejecuta la aplicación"""
    try:
        print("🚗 Iniciando ChileAutos - Sistema de Concesionaria")
        print("=" * 50)
        
        # Verificar que estamos en el directorio correcto
        if not os.path.exists("main_compact.py"):
            print("❌ Error: No se encontró main_compact.py")
            print("   Asegúrate de ejecutar este script desde el directorio del proyecto")
            return
        
        # Importar y ejecutar la aplicación
        print("📦 Importando módulos...")
        
        try:
            from main_simple import main as app_main
            print("🎯 Iniciando aplicación simplificada...")
            app_main()
        except Exception as e:
            print(f"⚠️ Error con aplicación simplificada: {e}")
            print("🔄 Intentando interfaz básica...")
            
            # Fallback a interfaz básica
            from test_simple_gui import main as simple_main
            simple_main()
        
    except ImportError as e:
        print(f"❌ Error de importación: {e}")
        print("   Verifica que todas las dependencias estén instaladas")
        print("   Ejecuta: pip install matplotlib")
        
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        print("\n📋 Detalles del error:")
        traceback.print_exc()
        
    finally:
        print("\n" + "=" * 50)
        print("👋 ChileAutos se ha cerrado")

if __name__ == "__main__":
    main() 