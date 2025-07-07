"""
Sistema de búsqueda con índices hash para optimizar consultas
"""

import time
import hashlib
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
import pandas as pd
import numpy as np

class HashSearchEngine:
    """
    Motor de búsqueda basado en índices hash para acceso rápido a datos.
    
    Este sistema implementa múltiples algoritmos de búsqueda:
    - Hash Simple: Búsqueda exacta O(1)
    - Hash por Rangos: Para precio y año
    - Hash Combinado: Intersección de múltiples criterios
    - B-Tree: Para búsquedas por rangos ordenados
    - Búsqueda Lineal: Para comparación de rendimiento
    """
    
    def __init__(self):
        """Inicializa el motor de búsqueda con índices hash"""
        # Índices hash por atributo
        self.hash_por_marca = {}      # hash['toyota'] = [id1, id2, id3]
        self.hash_por_modelo = {}     # hash['corolla'] = [id1, id5]
        self.hash_por_año = {}        # hash[2020] = [id2, id7, id9]
        self.hash_por_color = {}      # hash['blanco'] = [id1, id3]
        self.hash_por_tipo = {}       # hash['automovil'] = [id1, id3]
        self.hash_por_precio = {}     # hash por rangos de precio
        self.hash_por_estado = {}     # hash['disponible'] = [id1, id2]
        
        # Índices específicos por tipo de vehículo
        self.hash_automovil = {
            'puertas': {},            # hash[4] = [id1, id3]
            'combustible': {},        # hash['gasolina'] = [id1, id2]
            'transmision': {}         # hash['manual'] = [id1, id3]
        }
        
        self.hash_motocicleta = {
            'cilindrada': {},         # hash[600] = [id1, id2]
            'manubrio': {},           # hash['estándar'] = [id1, id3]
            'tipo_moto': {}           # hash['deportiva'] = [id1, id2]
        }
        
        self.hash_camion = {
            'carga_kg': {},           # hash[20000] = [id1, id2]
            'ejes': {},               # hash[3] = [id1, id3]
            'tipo_camion': {}         # hash['volquete'] = [id1, id2]
        }
        
        # Cache de resultados frecuentes
        self.cache_resultados = {}
        self.max_cache_size = 1000
        
        # Estadísticas de rendimiento
        self.estadisticas_busqueda = {
            'hash_simple': {'tiempo_total': 0, 'consultas': 0},
            'hash_combinado': {'tiempo_total': 0, 'consultas': 0},
            'hash_rango': {'tiempo_total': 0, 'consultas': 0},
            'b_tree': {'tiempo_total': 0, 'consultas': 0},
            'lineal': {'tiempo_total': 0, 'consultas': 0}
        }
    
    def construir_indices(self, vehiculos_df: pd.DataFrame):
        """
        Construye todos los índices hash automáticamente.
        
        Args:
            vehiculos_df (pd.DataFrame): DataFrame con los vehículos
        """
        print("Construyendo índices hash...")
        start_time = time.time()
        
        # Limpiar índices existentes
        self._limpiar_indices()
        
        # Construir índices básicos
        for _, vehiculo in vehiculos_df.iterrows():
            id_vehiculo = str(vehiculo['id_vehiculo'])
            
            # Índices básicos
            marca = str(vehiculo['marca']).lower()
            modelo = str(vehiculo['modelo']).lower()
            año = int(vehiculo['año'])
            color = str(vehiculo['color']).lower()
            tipo_vehiculo = str(vehiculo['tipo_vehiculo'])
            estado = str(vehiculo['estado'])
            
            self._agregar_a_hash(self.hash_por_marca, marca, id_vehiculo)
            self._agregar_a_hash(self.hash_por_modelo, modelo, id_vehiculo)
            self._agregar_a_hash(self.hash_por_año, año, id_vehiculo)
            self._agregar_a_hash(self.hash_por_color, color, id_vehiculo)
            self._agregar_a_hash(self.hash_por_tipo, tipo_vehiculo, id_vehiculo)
            self._agregar_a_hash(self.hash_por_estado, estado, id_vehiculo)
            
            # Índice por rangos de precio
            precio = float(vehiculo['precio'])
            rango_precio = self._obtener_rango_precio(precio)
            self._agregar_a_hash(self.hash_por_precio, rango_precio, id_vehiculo)
            
            # Índices específicos por tipo
            tipo_vehiculo = vehiculo['tipo_vehiculo']
            if tipo_vehiculo == 'automovil':
                self._construir_indices_automovil(vehiculo, id_vehiculo)
            elif tipo_vehiculo == 'motocicleta':
                self._construir_indices_motocicleta(vehiculo, id_vehiculo)
            elif tipo_vehiculo == 'camion':
                self._construir_indices_camion(vehiculo, id_vehiculo)
        
        tiempo_construccion = time.time() - start_time
        print(f"Índices construidos en {tiempo_construccion:.4f} segundos")
        self._mostrar_estadisticas_indices()
    
    def _limpiar_indices(self):
        """Limpia todos los índices hash"""
        self.hash_por_marca.clear()
        self.hash_por_modelo.clear()
        self.hash_por_año.clear()
        self.hash_por_color.clear()
        self.hash_por_tipo.clear()
        self.hash_por_precio.clear()
        self.hash_por_estado.clear()
        
        for hash_dict in self.hash_automovil.values():
            hash_dict.clear()
        for hash_dict in self.hash_motocicleta.values():
            hash_dict.clear()
        for hash_dict in self.hash_camion.values():
            hash_dict.clear()
    
    def _agregar_a_hash(self, hash_dict: Dict, clave: Any, valor: str):
        """Agrega un valor a un diccionario hash"""
        if clave not in hash_dict:
            hash_dict[clave] = []
        hash_dict[clave].append(str(valor))
    
    def _obtener_rango_precio(self, precio: float) -> str:
        """Obtiene el rango de precio para indexación"""
        if precio < 5000000:
            return "0-5M"
        elif precio < 15000000:
            return "5M-15M"
        elif precio < 30000000:
            return "15M-30M"
        else:
            return "30M+"
    
    def _construir_indices_automovil(self, vehiculo: pd.Series, id_vehiculo: str):
        """Construye índices específicos para automóviles"""
        puertas_val = vehiculo.get('puertas', 4)
        puertas = int(puertas_val) if puertas_val is not None else 4
        combustible = str(vehiculo.get('combustible', 'gasolina') or 'gasolina')
        transmision = str(vehiculo.get('transmision', 'manual') or 'manual')
        
        self._agregar_a_hash(self.hash_automovil['puertas'], puertas, id_vehiculo)
        self._agregar_a_hash(self.hash_automovil['combustible'], combustible, id_vehiculo)
        self._agregar_a_hash(self.hash_automovil['transmision'], transmision, id_vehiculo)
    
    def _construir_indices_motocicleta(self, vehiculo: pd.Series, id_vehiculo: str):
        """Construye índices específicos para motocicletas"""
        cilindrada_val = vehiculo.get('cilindrada', 0)
        cilindrada = int(cilindrada_val) if cilindrada_val is not None else 0
        manubrio = str(vehiculo.get('manubrio', 'estándar') or 'estándar')
        tipo_moto = str(vehiculo.get('tipo_moto', 'deportiva') or 'deportiva')
        
        self._agregar_a_hash(self.hash_motocicleta['cilindrada'], cilindrada, id_vehiculo)
        self._agregar_a_hash(self.hash_motocicleta['manubrio'], manubrio, id_vehiculo)
        self._agregar_a_hash(self.hash_motocicleta['tipo_moto'], tipo_moto, id_vehiculo)
    
    def _construir_indices_camion(self, vehiculo: pd.Series, id_vehiculo: str):
        """Construye índices específicos para camiones"""
        carga_kg_val = vehiculo.get('carga_kg', 0)
        carga_kg = int(carga_kg_val) if carga_kg_val is not None else 0
        ejes_val = vehiculo.get('ejes', 2)
        ejes = int(ejes_val) if ejes_val is not None else 2
        tipo_camion = str(vehiculo.get('tipo_camion', 'volquete') or 'volquete')
        
        self._agregar_a_hash(self.hash_camion['carga_kg'], carga_kg, id_vehiculo)
        self._agregar_a_hash(self.hash_camion['ejes'], ejes, id_vehiculo)
        self._agregar_a_hash(self.hash_camion['tipo_camion'], tipo_camion, id_vehiculo)
    
    def busqueda_hash_simple(self, atributo: str, valor: Any) -> Tuple[List[str], float]:
        """
        Búsqueda exacta O(1) usando hash.
        
        Args:
            atributo (str): Atributo a buscar
            valor (Any): Valor a buscar
            
        Returns:
            Tuple[List[str], float]: IDs encontrados y tiempo de ejecución
        """
        start_time = time.time()
        
        # Mapear atributo a índice hash correspondiente
        hash_dict = self._obtener_hash_dict(atributo)
        if hash_dict is None:
            return [], 0.0
        
        # Normalizar valor para búsqueda
        valor_normalizado = self._normalizar_valor(valor)
        
        # Búsqueda O(1) en hash
        resultados = hash_dict.get(valor_normalizado, [])
        
        tiempo_ejecucion = time.time() - start_time
        self._actualizar_estadisticas('hash_simple', tiempo_ejecucion)
        
        return resultados, tiempo_ejecucion
    
    def busqueda_hash_combinada(self, criterios: Dict[str, Any]) -> Tuple[List[str], float]:
        """
        Búsqueda combinada con múltiples criterios usando intersección de hash.
        
        Args:
            criterios (Dict[str, Any]): Diccionario con criterios de búsqueda
            
        Returns:
            Tuple[List[str], float]: IDs encontrados y tiempo de ejecución
        """
        start_time = time.time()
        
        if not criterios:
            return [], 0.0
        
        # Obtener resultados para cada criterio
        resultados_por_criterio = []
        
        for atributo, valor in criterios.items():
            if isinstance(valor, (list, tuple)) and len(valor) == 2:
                # Es un rango
                min_val, max_val = valor
                resultados, _ = self.busqueda_hash_rango(atributo, min_val, max_val)
            else:
                # Es un valor exacto
                resultados, _ = self.busqueda_hash_simple(atributo, valor)
            
            resultados_por_criterio.append(set(resultados))
        
        # Calcular intersección
        if resultados_por_criterio:
            resultados_finales = resultados_por_criterio[0]
            for resultados in resultados_por_criterio[1:]:
                resultados_finales = resultados_finales.intersection(resultados)
        else:
            resultados_finales = set()
        
        tiempo_ejecucion = time.time() - start_time
        self._actualizar_estadisticas('hash_combinado', tiempo_ejecucion)
        
        return list(resultados_finales), tiempo_ejecucion
    
    def busqueda_hash_rango(self, atributo: str, min_val: Any, max_val: Any) -> Tuple[List[str], float]:
        """
        Búsqueda por rangos usando hash.
        
        Args:
            atributo (str): Atributo a buscar
            min_val (Any): Valor mínimo
            max_val (Any): Valor máximo
            
        Returns:
            Tuple[List[str], float]: IDs encontrados y tiempo de ejecución
        """
        start_time = time.time()
        
        hash_dict = self._obtener_hash_dict(atributo)
        if hash_dict is None:
            return [], 0.0
        
        resultados = []
        
        # Buscar en todos los valores del hash que estén en el rango
        for valor, ids in hash_dict.items():
            if self._valor_en_rango(valor, min_val, max_val):
                resultados.extend(ids)
        
        tiempo_ejecucion = time.time() - start_time
        self._actualizar_estadisticas('hash_rango', tiempo_ejecucion)
        
        return resultados, tiempo_ejecucion
    
    def busqueda_b_tree(self, vehiculos_df: pd.DataFrame, atributo: str, 
                       min_val: Any, max_val: Any) -> Tuple[List[str], float]:
        """
        Búsqueda usando B-Tree (simulado con ordenamiento).
        
        Args:
            vehiculos_df (pd.DataFrame): DataFrame con vehículos
            atributo (str): Atributo a buscar
            min_val (Any): Valor mínimo
            max_val (Any): Valor máximo
            
        Returns:
            Tuple[List[str], float]: IDs encontrados y tiempo de ejecución
        """
        start_time = time.time()
        
        if atributo not in vehiculos_df.columns:
            return [], 0.0
        
        # Ordenar por el atributo (simulación de B-Tree)
        df_ordenado = vehiculos_df.sort_values(by=atributo)
        
        # Buscar en el rango
        resultados = []
        for _, vehiculo in df_ordenado.iterrows():
            valor = vehiculo[atributo]
            if self._valor_en_rango(valor, min_val, max_val):
                resultados.append(str(vehiculo['id_vehiculo']))
        
        tiempo_ejecucion = time.time() - start_time
        self._actualizar_estadisticas('b_tree', tiempo_ejecucion)
        
        return resultados, tiempo_ejecucion
    
    def busqueda_lineal(self, vehiculos_df: pd.DataFrame, criterios: Dict[str, Any]) -> Tuple[List[str], float]:
        """
        Búsqueda lineal para comparación de rendimiento.
        
        Args:
            vehiculos_df (pd.DataFrame): DataFrame con vehículos
            criterios (Dict[str, Any]): Criterios de búsqueda
            
        Returns:
            Tuple[List[str], float]: IDs encontrados y tiempo de ejecución
        """
        start_time = time.time()
        
        resultados = []
        
        for _, vehiculo in vehiculos_df.iterrows():
            if self._cumple_criterios(vehiculo, criterios):
                resultados.append(str(vehiculo['id_vehiculo']))
        
        tiempo_ejecucion = time.time() - start_time
        self._actualizar_estadisticas('lineal', tiempo_ejecucion)
        
        return resultados, tiempo_ejecucion
    
    def _obtener_hash_dict(self, atributo: str) -> Optional[Dict]:
        """Obtiene el diccionario hash correspondiente al atributo"""
        hash_dicts = {
            'marca': self.hash_por_marca,
            'modelo': self.hash_por_modelo,
            'año': self.hash_por_año,
            'color': self.hash_por_color,
            'tipo_vehiculo': self.hash_por_tipo,
            'estado': self.hash_por_estado,
            'precio': self.hash_por_precio,
            'puertas': self.hash_automovil['puertas'],
            'combustible': self.hash_automovil['combustible'],
            'transmision': self.hash_automovil['transmision'],
            'cilindrada': self.hash_motocicleta['cilindrada'],
            'manubrio': self.hash_motocicleta['manubrio'],
            'tipo_moto': self.hash_motocicleta['tipo_moto'],
            'carga_kg': self.hash_camion['carga_kg'],
            'ejes': self.hash_camion['ejes'],
            'tipo_camion': self.hash_camion['tipo_camion']
        }
        
        return hash_dicts.get(atributo)
    
    def _normalizar_valor(self, valor: Any) -> Any:
        """Normaliza un valor para búsqueda en hash"""
        if isinstance(valor, str):
            return valor.lower()
        return valor
    
    def _valor_en_rango(self, valor: Any, min_val: Any, max_val: Any) -> bool:
        """Verifica si un valor está en el rango especificado"""
        try:
            return min_val <= valor <= max_val
        except (TypeError, ValueError):
            return False
    
    def _cumple_criterios(self, vehiculo: pd.Series, criterios: Dict[str, Any]) -> bool:
        """Verifica si un vehículo cumple con los criterios de búsqueda"""
        for atributo, valor in criterios.items():
            if atributo not in vehiculo:
                return False
            
            vehiculo_valor = vehiculo[atributo]
            
            if isinstance(valor, (list, tuple)) and len(valor) == 2:
                # Es un rango
                min_val, max_val = valor
                if not self._valor_en_rango(vehiculo_valor, min_val, max_val):
                    return False
            else:
                # Es un valor exacto
                if str(vehiculo_valor).lower() != str(valor).lower():
                    return False
        
        return True
    
    def _actualizar_estadisticas(self, tipo_busqueda: str, tiempo: float):
        """Actualiza las estadísticas de rendimiento"""
        if tipo_busqueda in self.estadisticas_busqueda:
            self.estadisticas_busqueda[tipo_busqueda]['tiempo_total'] += tiempo
            self.estadisticas_busqueda[tipo_busqueda]['consultas'] += 1
    
    def obtener_estadisticas_rendimiento(self) -> Dict[str, Dict[str, float]]:
        """
        Obtiene estadísticas de rendimiento de todos los algoritmos.
        
        Returns:
            Dict[str, Dict[str, float]]: Estadísticas de rendimiento
        """
        estadisticas = {}
        
        for tipo, datos in self.estadisticas_busqueda.items():
            if datos['consultas'] > 0:
                estadisticas[tipo] = {
                    'tiempo_promedio': datos['tiempo_total'] / datos['consultas'],
                    'tiempo_total': datos['tiempo_total'],
                    'consultas': datos['consultas']
                }
            else:
                estadisticas[tipo] = {
                    'tiempo_promedio': 0.0,
                    'tiempo_total': 0.0,
                    'consultas': 0
                }
        
        return estadisticas
    
    def comparar_algoritmos(self, vehiculos_df: pd.DataFrame, criterios: Dict[str, Any]) -> Dict[str, Any]:
        """
        Compara el rendimiento de todos los algoritmos de búsqueda.
        
        Args:
            vehiculos_df (pd.DataFrame): DataFrame con vehículos
            criterios (Dict[str, Any]): Criterios de búsqueda
            
        Returns:
            Dict[str, Any]: Resultados de la comparación
        """
        resultados = {}
        
        # Búsqueda hash combinada
        ids_hash, tiempo_hash = self.busqueda_hash_combinada(criterios)
        resultados['hash_combinado'] = {
            'ids': ids_hash,
            'tiempo': tiempo_hash,
            'cantidad': len(ids_hash)
        }
        
        # Búsqueda lineal
        ids_lineal, tiempo_lineal = self.busqueda_lineal(vehiculos_df, criterios)
        resultados['lineal'] = {
            'ids': ids_lineal,
            'tiempo': tiempo_lineal,
            'cantidad': len(ids_lineal)
        }
        
        # Verificar consistencia
        consistente = set(ids_hash) == set(ids_lineal)
        
        # Calcular mejora de rendimiento
        if tiempo_lineal > 0:
            mejora = (tiempo_lineal - tiempo_hash) / tiempo_lineal * 100
        else:
            mejora = 0.0
        
        return {
            'resultados': resultados,
            'consistente': consistente,
            'mejora_rendimiento': mejora,
            'estadisticas': self.obtener_estadisticas_rendimiento()
        }
    
    def _mostrar_estadisticas_indices(self):
        """Muestra estadísticas de los índices construidos"""
        print(f"Índices construidos:")
        print(f"  - Marcas: {len(self.hash_por_marca)}")
        print(f"  - Modelos: {len(self.hash_por_modelo)}")
        print(f"  - Años: {len(self.hash_por_año)}")
        print(f"  - Colores: {len(self.hash_por_color)}")
        print(f"  - Tipos: {len(self.hash_por_tipo)}")
        print(f"  - Estados: {len(self.hash_por_estado)}")
        print(f"  - Rangos de precio: {len(self.hash_por_precio)}")
    
    def limpiar_cache(self):
        """Limpia el cache de resultados"""
        self.cache_resultados.clear()
    
    def obtener_tamaño_cache(self) -> int:
        """Retorna el tamaño actual del cache"""
        return len(self.cache_resultados) 