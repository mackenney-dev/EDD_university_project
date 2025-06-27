import pandas as pd
import os
from typing import List, Union, Optional
from .vehiculo import Vehiculo
from .automovil import Automovil
from .motocicleta import Motocicleta
from .camion import Camion


class Inventario:
    """
    Clase de inventario mejorada con integración completa de CSV
    para persistencia de datos y sincronización con archivos.
    """
    
    def __init__(self, csv_base_path: str = "."):
        """
        Inicializar inventario con integración CSV.
        
        Args:
            csv_base_path: Directorio base donde se encuentran los archivos CSV
        """
        self.__listado_vehiculos = []
        self.csv_base_path = csv_base_path
        self.csv_files = {
            'automoviles': os.path.join(csv_base_path, 'automoviles.csv'),
            'motocicletas': os.path.join(csv_base_path, 'motocicletas.csv'),
            'camiones': os.path.join(csv_base_path, 'camiones.csv')
        }
        
        # Cargar vehículos existentes desde CSV al inicializar
        self.cargar_desde_csv()

    def cargar_desde_csv(self):
        """Cargar todos los vehículos desde los archivos CSV."""
        self.__listado_vehiculos.clear()
        
        # Cargar automóviles
        self._cargar_vehiculos_tipo('automoviles')
        
        # Cargar motocicletas
        self._cargar_vehiculos_tipo('motocicletas')
        
        # Cargar camiones
        self._cargar_vehiculos_tipo('camiones')
        
        print(f"Inventario cargado: {len(self.__listado_vehiculos)} vehículos desde archivos CSV")

    def _cargar_vehiculos_tipo(self, tipo_vehiculo: str):
        """
        Cargar vehículos de un tipo específico desde CSV.
        
        Args:
            tipo_vehiculo: 'automoviles', 'motocicletas', o 'camiones'
        """
        csv_path = self.csv_files.get(tipo_vehiculo)
        if not csv_path or not os.path.exists(csv_path):
            return
        
        try:
            df = pd.read_csv(csv_path)
            
            for _, row in df.iterrows():
                try:
                    if tipo_vehiculo == 'automoviles':
                        vehiculo = Automovil(
                            int(row['ID']), 
                            str(row['Marca']), 
                            str(row['Modelo']),
                            int(row['Año']), 
                            str(row['Color']), 
                            float(row['Precio']),
                            int(row['Puertas']), 
                            str(row['Combustible'])
                        )
                    elif tipo_vehiculo == 'motocicletas':
                        vehiculo = Motocicleta(
                            int(row['ID']), 
                            str(row['Marca']), 
                            str(row['Modelo']),
                            int(row['Año']), 
                            str(row['Color']), 
                            float(row['Precio']),
                            int(row['Cilindrada']), 
                            str(row['Manubrio'])
                        )
                    elif tipo_vehiculo == 'camiones':
                        vehiculo = Camion(
                            int(row['ID']), 
                            str(row['Marca']), 
                            str(row['Modelo']),
                            int(row['Año']), 
                            str(row['Color']), 
                            float(row['Precio']),
                            float(row['Carga_kg']), 
                            int(row['Ejes'])
                        )
                    else:
                        continue
                    
                    # Establecer disponibilidad si la columna existe
                    if 'Disponible' in row and pd.notna(row['Disponible']):
                        if not bool(row['Disponible']):
                            vehiculo.vender()
                    
                    self.__listado_vehiculos.append(vehiculo)
                    
                except Exception as e:
                    print(f"Error al cargar vehículo ID {row.get('ID', 'unknown')} desde {tipo_vehiculo}: {e}")
                    continue
                    
        except Exception as e:
            print(f"Error al leer archivo CSV {csv_path}: {e}")

    def sincronizar_con_csv(self):
        """Sincronizar el inventario actual con los archivos CSV."""
        # Separar vehículos por tipo
        automoviles = []
        motocicletas = []
        camiones = []
        
        for vehiculo in self.__listado_vehiculos:
            if isinstance(vehiculo, Automovil):
                automoviles.append(vehiculo)
            elif isinstance(vehiculo, Motocicleta):
                motocicletas.append(vehiculo)
            elif isinstance(vehiculo, Camion):
                camiones.append(vehiculo)
        
        # Guardar cada tipo en su CSV correspondiente
        self._guardar_vehiculos_tipo(automoviles, 'automoviles')
        self._guardar_vehiculos_tipo(motocicletas, 'motocicletas')
        self._guardar_vehiculos_tipo(camiones, 'camiones')

    def _guardar_vehiculos_tipo(self, vehiculos: List[Vehiculo], tipo_vehiculo: str):
        """
        Guardar vehículos de un tipo específico en CSV.
        
        Args:
            vehiculos: Lista de vehículos del tipo específico
            tipo_vehiculo: 'automoviles', 'motocicletas', o 'camiones'
        """
        if not vehiculos:
            # Si no hay vehículos, crear archivo vacío con headers
            if tipo_vehiculo == 'automoviles':
                df = pd.DataFrame(columns=['ID', 'Marca', 'Modelo', 'Año', 'Color', 'Precio', 'Puertas', 'Combustible', 'Disponible'])
            elif tipo_vehiculo == 'motocicletas':
                df = pd.DataFrame(columns=['ID', 'Marca', 'Modelo', 'Año', 'Color', 'Precio', 'Cilindrada', 'Manubrio', 'Disponible'])
            elif tipo_vehiculo == 'camiones':
                df = pd.DataFrame(columns=['ID', 'Marca', 'Modelo', 'Año', 'Color', 'Precio', 'Carga_kg', 'Ejes', 'Disponible'])
        else:
            data = []
            for vehiculo in vehiculos:
                if tipo_vehiculo == 'automoviles' and isinstance(vehiculo, Automovil):
                    data.append({
                        'ID': vehiculo.get_id(),
                        'Marca': vehiculo.get_marca(),
                        'Modelo': vehiculo.get_modelo(),
                        'Año': vehiculo.get_anio(),
                        'Color': vehiculo.get_color(),
                        'Precio': vehiculo.get_precio(),
                        'Puertas': vehiculo.get_num_puertas(),
                        'Combustible': vehiculo.get_tipo_combustible(),
                        'Disponible': vehiculo.esta_disponible()
                    })
                elif tipo_vehiculo == 'motocicletas' and isinstance(vehiculo, Motocicleta):
                    data.append({
                        'ID': vehiculo.get_id(),
                        'Marca': vehiculo.get_marca(),
                        'Modelo': vehiculo.get_modelo(),
                        'Año': vehiculo.get_anio(),
                        'Color': vehiculo.get_color(),
                        'Precio': vehiculo.get_precio(),
                        'Cilindrada': vehiculo.get_cilindrada(),
                        'Manubrio': vehiculo.get_tipo_manubrio(),
                        'Disponible': vehiculo.esta_disponible()
                    })
                elif tipo_vehiculo == 'camiones' and isinstance(vehiculo, Camion):
                    data.append({
                        'ID': vehiculo.get_id(),
                        'Marca': vehiculo.get_marca(),
                        'Modelo': vehiculo.get_modelo(),
                        'Año': vehiculo.get_anio(),
                        'Color': vehiculo.get_color(),
                        'Precio': vehiculo.get_precio(),
                        'Carga_kg': vehiculo.get_capacidad_carga(),
                        'Ejes': vehiculo.get_num_ejes(),
                        'Disponible': vehiculo.esta_disponible()
                    })
            
            df = pd.DataFrame(data)
        
        # Guardar en CSV
        try:
            csv_path = self.csv_files[tipo_vehiculo]
            df.to_csv(csv_path, index=False)
            print(f"Guardados {len(df)} vehículos en {csv_path}")
        except Exception as e:
            print(f"Error al guardar {tipo_vehiculo} en CSV: {e}")

    def agregar_vehiculo(self, vehiculo: Vehiculo):
        """
        Agregar vehículo al inventario y sincronizar con CSV.
        
        Args:
            vehiculo: Vehículo a agregar
        """
        # Verificar que no exista un vehículo con el mismo ID
        if self.buscar_vehiculo(vehiculo.get_id()) is not None:
            print(f"Ya existe un vehículo con ID {vehiculo.get_id()}")
            return False
        
        self.__listado_vehiculos.append(vehiculo)
        print(f"Vehículo agregado: {vehiculo}")
        
        # Sincronizar inmediatamente con CSV
        self.sincronizar_con_csv()
        return True

    def eliminar_vehiculo(self, vehiculo: Vehiculo):
        """
        Eliminar vehículo del inventario y sincronizar con CSV.
        
        Args:
            vehiculo: Vehículo a eliminar
        """
        if vehiculo in self.__listado_vehiculos:
            self.__listado_vehiculos.remove(vehiculo)
            print(f"Vehículo eliminado: {vehiculo}")
            
            # Sincronizar con CSV
            self.sincronizar_con_csv()
            return True
        else:
            print("El vehículo no está en el inventario.")
            return False

    def eliminar_vehiculo_por_id(self, id_vehiculo: int):
        """
        Eliminar vehículo por ID y sincronizar con CSV.
        
        Args:
            id_vehiculo: ID del vehículo a eliminar
        """
        vehiculo = self.buscar_vehiculo(id_vehiculo)
        if vehiculo:
            return self.eliminar_vehiculo(vehiculo)
        else:
            print(f"No se encontró vehículo con ID {id_vehiculo}")
            return False

    def marcar_como_vendido(self, id_vehiculo: int):
        """
        Marcar un vehículo como vendido y actualizar CSV.
        
        Args:
            id_vehiculo: ID del vehículo vendido
        """
        vehiculo = self.buscar_vehiculo(id_vehiculo)
        if vehiculo and vehiculo.esta_disponible():
            vehiculo.vender()
            print(f"Vehículo ID {id_vehiculo} marcado como vendido")
            
            # Actualizar CSV inmediatamente
            self.sincronizar_con_csv()
            return True
        else:
            print(f"No se pudo marcar como vendido el vehículo ID {id_vehiculo}")
            return False

    def buscar_vehiculo(self, id_vehiculo: int) -> Optional[Vehiculo]:
        """
        Buscar vehículo por ID.
        
        Args:
            id_vehiculo: ID del vehículo a buscar
            
        Returns:
            Vehículo encontrado o None
        """
        for vehiculo in self.__listado_vehiculos:
            if vehiculo.get_id() == id_vehiculo:
                return vehiculo
        return None

    def buscar_por_marca(self, marca: str) -> List[Vehiculo]:
        """
        Buscar vehículos por marca.
        
        Args:
            marca: Marca a buscar
            
        Returns:
            Lista de vehículos de la marca especificada
        """
        marca_lower = marca.lower()
        return [v for v in self.__listado_vehiculos 
                if v.get_marca().lower() == marca_lower]

    def buscar_por_modelo(self, modelo: str) -> List[Vehiculo]:
        """
        Buscar vehículos por modelo.
        
        Args:
            modelo: Modelo a buscar
            
        Returns:
            Lista de vehículos del modelo especificado
        """
        modelo_lower = modelo.lower()
        return [v for v in self.__listado_vehiculos 
                if v.get_modelo().lower() == modelo_lower]

    def buscar_por_rango_precio(self, precio_min: float, precio_max: float) -> List[Vehiculo]:
        """
        Buscar vehículos en un rango de precio.
        
        Args:
            precio_min: Precio mínimo
            precio_max: Precio máximo
            
        Returns:
            Lista de vehículos en el rango de precio
        """
        return [v for v in self.__listado_vehiculos 
                if precio_min <= v.get_precio() <= precio_max]

    def buscar_por_año(self, año: int) -> List[Vehiculo]:
        """
        Buscar vehículos por año.
        
        Args:
            año: Año a buscar
            
        Returns:
            Lista de vehículos del año especificado
        """
        return [v for v in self.__listado_vehiculos 
                if v.get_anio() == año]

    def vehiculos_disponibles(self) -> List[Vehiculo]:
        """
        Obtener lista de vehículos disponibles.
        
        Returns:
            Lista de vehículos disponibles para venta
        """
        return [v for v in self.__listado_vehiculos if v.esta_disponible()]

    def vehiculos_vendidos(self) -> List[Vehiculo]:
        """
        Obtener lista de vehículos vendidos.
        
        Returns:
            Lista de vehículos ya vendidos
        """
        return [v for v in self.__listado_vehiculos if not v.esta_disponible()]

    def obtener_por_tipo(self, tipo_vehiculo: str) -> List[Vehiculo]:
        """
        Obtener vehículos por tipo.
        
        Args:
            tipo_vehiculo: 'automovil', 'motocicleta', o 'camion'
            
        Returns:
            Lista de vehículos del tipo especificado
        """
        tipo_lower = tipo_vehiculo.lower()
        resultado = []
        
        for vehiculo in self.__listado_vehiculos:
            if (tipo_lower == 'automovil' and isinstance(vehiculo, Automovil)) or \
               (tipo_lower == 'motocicleta' and isinstance(vehiculo, Motocicleta)) or \
               (tipo_lower == 'camion' and isinstance(vehiculo, Camion)):
                resultado.append(vehiculo)
        
        return resultado

    def obtener_estadisticas(self) -> dict:
        """
        Obtener estadísticas del inventario.
        
        Returns:
            Diccionario con estadísticas del inventario
        """
        total = len(self.__listado_vehiculos)
        disponibles = len(self.vehiculos_disponibles())
        vendidos = len(self.vehiculos_vendidos())
        
        automoviles = len(self.obtener_por_tipo('automovil'))
        motocicletas = len(self.obtener_por_tipo('motocicleta'))
        camiones = len(self.obtener_por_tipo('camion'))
        
        precios = [v.get_precio() for v in self.__listado_vehiculos]
        precio_promedio = sum(precios) / len(precios) if precios else 0
        precio_min = min(precios) if precios else 0
        precio_max = max(precios) if precios else 0
        
        return {
            'total_vehiculos': total,
            'disponibles': disponibles,
            'vendidos': vendidos,
            'automoviles': automoviles,
            'motocicletas': motocicletas,
            'camiones': camiones,
            'precio_promedio': precio_promedio,
            'precio_minimo': precio_min,
            'precio_maximo': precio_max,
            'valor_total_inventario': sum(v.get_precio() for v in self.vehiculos_disponibles())
        }

    def generar_siguiente_id(self) -> int:
        """
        Generar el siguiente ID disponible para un nuevo vehículo.
        
        Returns:
            Siguiente ID disponible
        """
        if not self.__listado_vehiculos:
            return 1
        
        max_id = max(v.get_id() for v in self.__listado_vehiculos)
        return max_id + 1

    def actualizar_precios(self, porcentaje_cambio: float):
        """
        Actualizar precios de todos los vehículos disponibles.
        
        Args:
            porcentaje_cambio: Porcentaje de cambio (positivo para aumentar, negativo para disminuir)
        """
        vehiculos_actualizados = 0
        
        for vehiculo in self.vehiculos_disponibles():
            precio_actual = vehiculo.get_precio()
            nuevo_precio = precio_actual * (1 + porcentaje_cambio / 100)
            vehiculo._Vehiculo__precio = nuevo_precio
            vehiculos_actualizados += 1
        
        if vehiculos_actualizados > 0:
            self.sincronizar_con_csv()
            print(f"Precios actualizados para {vehiculos_actualizados} vehículos ({porcentaje_cambio:+.1f}%)")

    def exportar_inventario_completo(self, ruta_archivo: str):
        """
        Exportar todo el inventario a un archivo CSV único.
        
        Args:
            ruta_archivo: Ruta donde guardar el archivo exportado
        """
        data = []
        
        for vehiculo in self.__listado_vehiculos:
            row = {
                'ID': vehiculo.get_id(),
                'Tipo': vehiculo.__class__.__name__,
                'Marca': vehiculo.get_marca(),
                'Modelo': vehiculo.get_modelo(),
                'Año': vehiculo.get_anio(),
                'Color': vehiculo.get_color(),
                'Precio': vehiculo.get_precio(),
                'Disponible': vehiculo.esta_disponible()
            }
            
            # Agregar campos específicos según el tipo
            if isinstance(vehiculo, Automovil):
                row['Puertas'] = vehiculo.get_num_puertas()
                row['Combustible'] = vehiculo.get_tipo_combustible()
                row['Cilindrada'] = None
                row['Manubrio'] = None
                row['Carga_kg'] = None
                row['Ejes'] = None
            elif isinstance(vehiculo, Motocicleta):
                row['Puertas'] = None
                row['Combustible'] = None
                row['Cilindrada'] = vehiculo.get_cilindrada()
                row['Manubrio'] = vehiculo.get_tipo_manubrio()
                row['Carga_kg'] = None
                row['Ejes'] = None
            elif isinstance(vehiculo, Camion):
                row['Puertas'] = None
                row['Combustible'] = None
                row['Cilindrada'] = None
                row['Manubrio'] = None
                row['Carga_kg'] = vehiculo.get_capacidad_carga()
                row['Ejes'] = vehiculo.get_num_ejes()
            
            data.append(row)
        
        try:
            df = pd.DataFrame(data)
            df.to_csv(ruta_archivo, index=False)
            print(f"Inventario completo exportado a: {ruta_archivo}")
        except Exception as e:
            print(f"Error al exportar inventario: {e}")

    def recargar_desde_csv(self):
        """Recargar completamente el inventario desde archivos CSV."""
        print("Recargando inventario desde archivos CSV...")
        self.cargar_desde_csv()

    def __len__(self):
        """Retorna la cantidad total de vehículos en el inventario."""
        return len(self.__listado_vehiculos)

    def __str__(self):
        """Representación en string del inventario."""
        if not self.__listado_vehiculos:
            return "Inventario vacío"
        
        vehiculos_str = "\n".join(str(v) for v in self.__listado_vehiculos)
        stats = self.obtener_estadisticas()
        
        return f"""Inventario de Vehículos:
=========================
Total: {stats['total_vehiculos']} vehículos
Disponibles: {stats['disponibles']}
Vendidos: {stats['vendidos']}
Automóviles: {stats['automoviles']}
Motocicletas: {stats['motocicletas']}
Camiones: {stats['camiones']}
Valor total disponible: ${stats['valor_total_inventario']:,.2f}

Listado de vehículos:
{vehiculos_str}"""

    def __iter__(self):
        """Hace el inventario iterable."""
        return iter(self.__listado_vehiculos)

    def __contains__(self, vehiculo):
        """Permite usar 'in' para verificar si un vehículo está en el inventario."""
        return vehiculo in self.__listado_vehiculos