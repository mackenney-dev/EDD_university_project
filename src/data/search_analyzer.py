"""
Analizador de rendimiento de búsqueda para la concesionaria
"""

import time
import pandas as pd
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np

from .search_engine import HashSearchEngine

class SearchAnalyzer:
    """
    Analizador de rendimiento para comparar diferentes algoritmos de búsqueda.
    
    Este módulo proporciona:
    - Comparación de rendimiento entre algoritmos
    - Análisis de escalabilidad
    - Visualizaciones de rendimiento
    - Recomendaciones de optimización
    """
    
    def __init__(self, search_engine: HashSearchEngine):
        """
        Inicializa el analizador de búsqueda.
        
        Args:
            search_engine (HashSearchEngine): Motor de búsqueda a analizar
        """
        self.search_engine = search_engine
        self.resultados_analisis = {}
        self.historial_consultas = []
    
    def analizar_rendimiento_completo(self, vehiculos_df: pd.DataFrame, 
                                    consultas_ejemplo: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Realiza un análisis completo de rendimiento.
        
        Args:
            vehiculos_df (pd.DataFrame): DataFrame con vehículos
            consultas_ejemplo (List[Dict[str, Any]]): Lista de consultas de ejemplo
            
        Returns:
            Dict[str, Any]: Resultados del análisis completo
        """
        print("Iniciando análisis completo de rendimiento...")
        
        # Construir índices si no están construidos
        if not self.search_engine.hash_por_marca:
            self.search_engine.construir_indices(vehiculos_df)
        
        resultados = {
            'fecha_analisis': datetime.now().isoformat(),
            'total_vehiculos': len(vehiculos_df),
            'consultas_analizadas': len(consultas_ejemplo),
            'resultados_por_consulta': [],
            'estadisticas_generales': {},
            'recomendaciones': []
        }
        
        # Analizar cada consulta
        for i, consulta in enumerate(consultas_ejemplo):
            print(f"Analizando consulta {i+1}/{len(consultas_ejemplo)}: {consulta}")
            
            resultado_consulta = self._analizar_consulta(vehiculos_df, consulta)
            resultados['resultados_por_consulta'].append(resultado_consulta)
            
            # Guardar en historial
            self.historial_consultas.append({
                'consulta': consulta,
                'resultado': resultado_consulta,
                'timestamp': datetime.now()
            })
        
        # Calcular estadísticas generales
        resultados['estadisticas_generales'] = self._calcular_estadisticas_generales()
        
        # Generar recomendaciones
        resultados['recomendaciones'] = self._generar_recomendaciones(resultados)
        
        self.resultados_analisis = resultados
        return resultados
    
    def _analizar_consulta(self, vehiculos_df: pd.DataFrame, 
                          consulta: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analiza una consulta específica.
        
        Args:
            vehiculos_df (pd.DataFrame): DataFrame con vehículos
            consulta (Dict[str, Any]): Consulta a analizar
            
        Returns:
            Dict[str, Any]: Resultados del análisis de la consulta
        """
        resultado = {
            'consulta': consulta,
            'algoritmos': {},
            'mejor_algoritmo': None,
            'mejora_rendimiento': 0.0
        }
        
        # Probar búsqueda hash combinada
        ids_hash, tiempo_hash = self.search_engine.busqueda_hash_combinada(consulta)
        resultado['algoritmos']['hash_combinado'] = {
            'ids': ids_hash,
            'tiempo': tiempo_hash,
            'cantidad': len(ids_hash)
        }
        
        # Probar búsqueda lineal
        ids_lineal, tiempo_lineal = self.search_engine.busqueda_lineal(vehiculos_df, consulta)
        resultado['algoritmos']['lineal'] = {
            'ids': ids_lineal,
            'tiempo': tiempo_lineal,
            'cantidad': len(ids_lineal)
        }
        
        # Verificar consistencia
        resultado['consistente'] = set(ids_hash) == set(ids_lineal)
        
        # Determinar mejor algoritmo
        if tiempo_hash < tiempo_lineal:
            resultado['mejor_algoritmo'] = 'hash_combinado'
            if tiempo_lineal > 0:
                resultado['mejora_rendimiento'] = (tiempo_lineal - tiempo_hash) / tiempo_lineal * 100
        else:
            resultado['mejor_algoritmo'] = 'lineal'
        
        return resultado
    
    def _calcular_estadisticas_generales(self) -> Dict[str, Any]:
        """Calcula estadísticas generales del análisis"""
        if not self.historial_consultas:
            return {}
        
        tiempos_hash = []
        tiempos_lineal = []
        mejoras = []
        consultas_consistentes = 0
        
        for historial in self.historial_consultas:
            resultado = historial['resultado']
            
            tiempo_hash = resultado['algoritmos']['hash_combinado']['tiempo']
            tiempo_lineal = resultado['algoritmos']['lineal']['tiempo']
            
            tiempos_hash.append(tiempo_hash)
            tiempos_lineal.append(tiempo_lineal)
            
            if resultado['consistente']:
                consultas_consistentes += 1
            
            mejoras.append(resultado['mejora_rendimiento'])
        
        return {
            'tiempo_promedio_hash': np.mean(tiempos_hash),
            'tiempo_promedio_lineal': np.mean(tiempos_lineal),
            'mejora_promedio': np.mean(mejoras),
            'consultas_consistentes': consultas_consistentes,
            'total_consultas': len(self.historial_consultas),
            'porcentaje_consistencia': (consultas_consistentes / len(self.historial_consultas)) * 100
        }
    
    def _generar_recomendaciones(self, resultados: Dict[str, Any]) -> List[str]:
        """Genera recomendaciones basadas en el análisis"""
        recomendaciones = []
        stats = resultados['estadisticas_generales']
        
        if not stats:
            return ["No hay suficientes datos para generar recomendaciones"]
        
        # Análisis de rendimiento
        if stats['mejora_promedio'] > 50:
            recomendaciones.append("Excelente rendimiento del algoritmo hash. Considerar implementación en producción.")
        elif stats['mejora_promedio'] > 20:
            recomendaciones.append("Buen rendimiento del algoritmo hash. Beneficios significativos observados.")
        else:
            recomendaciones.append("Rendimiento similar entre algoritmos. Considerar optimizaciones adicionales.")
        
        # Análisis de consistencia
        if stats['porcentaje_consistencia'] < 100:
            recomendaciones.append(f"Advertencia: {100 - stats['porcentaje_consistencia']:.1f}% de consultas inconsistentes.")
        
        # Análisis de escalabilidad
        if stats['tiempo_promedio_lineal'] > 0.1:
            recomendaciones.append("Tiempo de búsqueda lineal alto. Considerar optimización de índices.")
        
        return recomendaciones
    
    def generar_consultas_ejemplo(self, vehiculos_df: pd.DataFrame) -> List[Dict[str, Any]]:
        """
        Genera consultas de ejemplo para análisis.
        
        Args:
            vehiculos_df (pd.DataFrame): DataFrame con vehículos
            
        Returns:
            List[Dict[str, Any]]: Lista de consultas de ejemplo
        """
        consultas = []
        
        # Consultas simples
        if 'marca' in vehiculos_df.columns:
            marcas_unicas = vehiculos_df['marca'].unique()[:3]
            for marca in marcas_unicas:
                consultas.append({'marca': marca})
        
        if 'tipo_vehiculo' in vehiculos_df.columns:
            tipos_unicos = vehiculos_df['tipo_vehiculo'].unique()
            for tipo in tipos_unicos:
                consultas.append({'tipo_vehiculo': tipo})
        
        # Consultas combinadas
        if 'marca' in vehiculos_df.columns and 'tipo_vehiculo' in vehiculos_df.columns:
            for marca in marcas_unicas[:2]:
                for tipo in tipos_unicos[:2]:
                    consultas.append({'marca': marca, 'tipo_vehiculo': tipo})
        
        # Consultas por rangos
        if 'precio' in vehiculos_df.columns:
            precio_min = vehiculos_df['precio'].min()
            precio_max = vehiculos_df['precio'].max()
            precio_medio = (precio_min + precio_max) / 2
            
            consultas.append({'precio': [precio_min, precio_medio]})
            consultas.append({'precio': [precio_medio, precio_max]})
        
        if 'año' in vehiculos_df.columns:
            año_min = vehiculos_df['año'].min()
            año_max = vehiculos_df['año'].max()
            año_medio = (año_min + año_max) // 2
            
            consultas.append({'año': [año_medio, año_max]})
        
        # Consultas complejas
        if len(consultas) >= 2:
            consultas.append({
                'marca': marcas_unicas[0] if marcas_unicas else 'toyota',
                'tipo_vehiculo': tipos_unicos[0] if tipos_unicos else 'automovil',
                'estado': 'disponible'
            })
        
        return consultas[:10]  # Limitar a 10 consultas
    
    def generar_reporte(self, resultados: Dict[str, Any]) -> str:
        """
        Genera un reporte en formato texto.
        
        Args:
            resultados (Dict[str, Any]): Resultados del análisis
            
        Returns:
            str: Reporte formateado
        """
        reporte = []
        reporte.append("=" * 60)
        reporte.append("REPORTE DE ANÁLISIS DE RENDIMIENTO DE BÚSQUEDA")
        reporte.append("=" * 60)
        reporte.append(f"Fecha: {resultados['fecha_analisis']}")
        reporte.append(f"Total de vehículos: {resultados['total_vehiculos']}")
        reporte.append(f"Consultas analizadas: {resultados['consultas_analizadas']}")
        reporte.append("")
        
        # Estadísticas generales
        stats = resultados['estadisticas_generales']
        if stats:
            reporte.append("ESTADÍSTICAS GENERALES:")
            reporte.append("-" * 30)
            reporte.append(f"Tiempo promedio hash: {stats['tiempo_promedio_hash']:.6f} segundos")
            reporte.append(f"Tiempo promedio lineal: {stats['tiempo_promedio_lineal']:.6f} segundos")
            reporte.append(f"Mejora promedio: {stats['mejora_promedio']:.2f}%")
            reporte.append(f"Consultas consistentes: {stats['consultas_consistentes']}/{stats['total_consultas']}")
            reporte.append(f"Porcentaje de consistencia: {stats['porcentaje_consistencia']:.1f}%")
            reporte.append("")
        
        # Resultados por consulta
        reporte.append("RESULTADOS POR CONSULTA:")
        reporte.append("-" * 30)
        
        for i, resultado in enumerate(resultados['resultados_por_consulta']):
            consulta = resultado['consulta']
            mejor_algoritmo = resultado['mejor_algoritmo']
            mejora = resultado['mejora_rendimiento']
            consistente = "✓" if resultado['consistente'] else "✗"
            
            reporte.append(f"Consulta {i+1}: {consulta}")
            reporte.append(f"  Mejor algoritmo: {mejor_algoritmo}")
            reporte.append(f"  Mejora: {mejora:.2f}%")
            reporte.append(f"  Consistente: {consistente}")
            reporte.append("")
        
        # Recomendaciones
        if resultados['recomendaciones']:
            reporte.append("RECOMENDACIONES:")
            reporte.append("-" * 30)
            for recomendacion in resultados['recomendaciones']:
                reporte.append(f"• {recomendacion}")
            reporte.append("")
        
        reporte.append("=" * 60)
        
        return "\n".join(reporte)
    
    def guardar_reporte(self, resultados: Dict[str, Any], archivo: str = "reporte_busqueda.txt"):
        """
        Guarda el reporte en un archivo.
        
        Args:
            resultados (Dict[str, Any]): Resultados del análisis
            archivo (str): Nombre del archivo
        """
        reporte = self.generar_reporte(resultados)
        
        try:
            with open(archivo, 'w', encoding='utf-8') as f:
                f.write(reporte)
            print(f"Reporte guardado en: {archivo}")
        except Exception as e:
            print(f"Error guardando reporte: {e}")
    
    def limpiar_historial(self):
        """Limpia el historial de consultas"""
        self.historial_consultas.clear()
        self.resultados_analisis.clear()
    
    def obtener_estadisticas_historial(self) -> Dict[str, Any]:
        """Obtiene estadísticas del historial de consultas"""
        if not self.historial_consultas:
            return {}
        
        return {
            'total_consultas': len(self.historial_consultas),
            'fecha_primera': min(h['timestamp'] for h in self.historial_consultas),
            'fecha_ultima': max(h['timestamp'] for h in self.historial_consultas),
            'consultas_por_dia': len(self.historial_consultas) / max(1, (max(h['timestamp'] for h in self.historial_consultas) - min(h['timestamp'] for h in self.historial_consultas)).days)
        } 