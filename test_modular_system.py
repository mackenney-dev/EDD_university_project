"""
Script de prueba para el sistema modular de la concesionaria
Demuestra las funcionalidades mejoradas incluyendo:
- Migración a Parquet
- Análisis de búsqueda
- Comparación de rendimiento
- Estadísticas del sistema
"""

import sys
import os
import pandas as pd
from datetime import datetime

# Agregar el directorio raíz al path para imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data.data_manager import DataManager
from src.data.search_engine import HashSearchEngine
from src.data.search_analyzer import SearchAnalyzer
from src.data.parquet_manager import ParquetManager

def test_parquet_migration():
    """Prueba la migración a Parquet"""
    print("\n" + "="*60)
    print("PRUEBA DE MIGRACIÓN A PARQUET")
    print("="*60)
    
    try:
        # Inicializar gestor de Parquet
        parquet_manager = ParquetManager()
        
        # Verificar estado actual
        estado_migracion = parquet_manager.verificar_migracion_completa()
        print("Estado actual de migración:")
        for archivo, existe in estado_migracion.items():
            estado = "✓ Migrado" if existe else "✗ No migrado"
            print(f"  {archivo}: {estado}")
        
        # Realizar migración
        print("\nIniciando migración...")
        resultados = parquet_manager.migrar_todos_los_csv()
        
        print("\nResultados de la migración:")
        for archivo, exito in resultados.items():
            estado = "✓ Exitoso" if exito else "✗ Falló"
            print(f"  {archivo}: {estado}")
        
        # Obtener estadísticas
        print("\nEstadísticas de archivos Parquet:")
        stats = parquet_manager.obtener_estadisticas_todos()
        for archivo, estadisticas in stats.items():
            print(f"  {archivo}:")
            print(f"    Tamaño: {estadisticas['tamaño_mb']:.2f} MB")
            print(f"    Filas: {estadisticas['num_filas']}")
            print(f"    Columnas: {estadisticas['num_columnas']}")
            print(f"    Compresión: {estadisticas['compression']}")
        
        return True
        
    except Exception as e:
        print(f"Error en migración: {e}")
        return False

def test_search_analysis():
    """Prueba el análisis de búsqueda"""
    print("\n" + "="*60)
    print("PRUEBA DE ANÁLISIS DE BÚSQUEDA")
    print("="*60)
    
    try:
        # Inicializar componentes
        data_manager = DataManager(use_parquet=True)
        data_manager.initialize_data()
        
        search_engine = HashSearchEngine()
        search_analyzer = SearchAnalyzer(search_engine)
        
        # Obtener datos de vehículos
        vehiculos_df = data_manager.get_dataframe_vehiculos()
        
        if vehiculos_df.empty:
            print("No hay datos de vehículos para analizar")
            return False
        
        print(f"Total de vehículos: {len(vehiculos_df)}")
        
        # Generar consultas de ejemplo
        consultas_ejemplo = search_analyzer.generar_consultas_ejemplo(vehiculos_df)
        print(f"Consultas generadas: {len(consultas_ejemplo)}")
        
        # Realizar análisis
        print("\nRealizando análisis de rendimiento...")
        resultados = search_analyzer.analizar_rendimiento_completo(
            vehiculos_df, consultas_ejemplo
        )
        
        # Mostrar resultados
        stats = resultados['estadisticas_generales']
        if stats:
            print("\nResultados del análisis:")
            print(f"  Tiempo promedio hash: {stats['tiempo_promedio_hash']:.6f} segundos")
            print(f"  Tiempo promedio lineal: {stats['tiempo_promedio_lineal']:.6f} segundos")
            print(f"  Mejora promedio: {stats['mejora_promedio']:.2f}%")
            print(f"  Consultas consistentes: {stats['consultas_consistentes']}/{stats['total_consultas']}")
            print(f"  Porcentaje de consistencia: {stats['porcentaje_consistencia']:.1f}%")
        
        # Mostrar recomendaciones
        print("\nRecomendaciones:")
        for recomendacion in resultados['recomendaciones']:
            print(f"  • {recomendacion}")
        
        # Guardar reporte
        search_analyzer.guardar_reporte(resultados, "test_report.txt")
        print("\nReporte guardado como 'test_report.txt'")
        
        return True
        
    except Exception as e:
        print(f"Error en análisis de búsqueda: {e}")
        return False

def test_performance_comparison():
    """Prueba la comparación de rendimiento CSV vs Parquet"""
    print("\n" + "="*60)
    print("PRUEBA DE COMPARACIÓN CSV vs PARQUET")
    print("="*60)
    
    try:
        parquet_manager = ParquetManager()
        
        # Comparar rendimiento para cada archivo
        archivos = ['users', 'vehicles', 'transactions']
        
        for archivo in archivos:
            print(f"\nComparando rendimiento para {archivo}:")
            resultado = parquet_manager.comparar_rendimiento_csv_vs_parquet(archivo)
            
            if resultado['csv_existe'] and resultado['parquet_existe']:
                print(f"  Tiempo CSV: {resultado['tiempo_csv']:.6f} segundos")
                print(f"  Tiempo Parquet: {resultado['tiempo_parquet']:.6f} segundos")
                print(f"  Mejora: {resultado['mejora_rendimiento']:.2f}%")
                print(f"  Consistente: {'✓' if resultado['consistente'] else '✗'}")
            else:
                print(f"  CSV existe: {'✓' if resultado['csv_existe'] else '✗'}")
                print(f"  Parquet existe: {'✓' if resultado['parquet_existe'] else '✗'}")
        
        return True
        
    except Exception as e:
        print(f"Error en comparación de rendimiento: {e}")
        return False

def test_system_statistics():
    """Prueba las estadísticas del sistema"""
    print("\n" + "="*60)
    print("PRUEBA DE ESTADÍSTICAS DEL SISTEMA")
    print("="*60)
    
    try:
        # Inicializar componentes
        data_manager = DataManager(use_parquet=True)
        data_manager.initialize_data()
        
        search_engine = HashSearchEngine()
        parquet_manager = ParquetManager()
        
        # Obtener estadísticas de Parquet
        stats_parquet = parquet_manager.obtener_estadisticas_todos()
        print("\nEstadísticas de archivos Parquet:")
        for archivo, stats in stats_parquet.items():
            print(f"  {archivo}:")
            print(f"    Tamaño: {stats['tamaño_mb']:.2f} MB")
            print(f"    Filas: {stats['num_filas']}")
            print(f"    Columnas: {stats['num_columnas']}")
            print(f"    Compresión: {stats['compression']}")
        
        # Obtener estadísticas de búsqueda
        stats_search = search_engine.obtener_estadisticas_rendimiento()
        print("\nEstadísticas de rendimiento de búsqueda:")
        for algoritmo, stats in stats_search.items():
            print(f"  {algoritmo}:")
            print(f"    Consultas: {stats['consultas']}")
            print(f"    Tiempo promedio: {stats['tiempo_promedio']:.6f} segundos")
            print(f"    Tiempo total: {stats['tiempo_total']:.6f} segundos")
        
        return True
        
    except Exception as e:
        print(f"Error obteniendo estadísticas: {e}")
        return False

def main():
    """Función principal de pruebas"""
    print("INICIANDO PRUEBAS DEL SISTEMA MODULAR")
    print("="*60)
    print(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Ejecutar pruebas
    pruebas = [
        ("Migración a Parquet", test_parquet_migration),
        ("Análisis de Búsqueda", test_search_analysis),
        ("Comparación CSV vs Parquet", test_performance_comparison),
        ("Estadísticas del Sistema", test_system_statistics)
    ]
    
    resultados = {}
    
    for nombre, funcion in pruebas:
        print(f"\n{'='*20} {nombre} {'='*20}")
        try:
            resultado = funcion()
            resultados[nombre] = resultado
            estado = "✓ EXITOSO" if resultado else "✗ FALLÓ"
            print(f"\n{nombre}: {estado}")
        except Exception as e:
            print(f"\n{nombre}: ✗ ERROR - {e}")
            resultados[nombre] = False
    
    # Resumen final
    print("\n" + "="*60)
    print("RESUMEN DE PRUEBAS")
    print("="*60)
    
    exitosos = sum(1 for resultado in resultados.values() if resultado)
    total = len(resultados)
    
    for nombre, resultado in resultados.items():
        estado = "✓ EXITOSO" if resultado else "✗ FALLÓ"
        print(f"  {nombre}: {estado}")
    
    print(f"\nTotal: {exitosos}/{total} pruebas exitosas")
    
    if exitosos == total:
        print("🎉 ¡Todas las pruebas fueron exitosas!")
    else:
        print("⚠️  Algunas pruebas fallaron. Revisar los errores anteriores.")
    
    print("\nPruebas completadas.")

if __name__ == "__main__":
    main() 