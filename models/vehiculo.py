"""
Modelo de Vehículo y sus clases heredadas con encapsulamiento completo
"""

from abc import ABC, abstractmethod
import os
from datetime import datetime
from typing import Dict, Any

class Vehiculo(ABC):
    """
    Clase base abstracta para todos los vehículos de la concesionaria.
    
    Esta clase implementa encapsulamiento completo con atributos privados
    y métodos públicos para acceder y modificar los datos.
    
    Attributes:
        _id_vehiculo (str): Identificador único del vehículo
        _marca (str): Marca del vehículo
        _modelo (str): Modelo del vehículo
        _año (int): Año de fabricación
        _color (str): Color del vehículo
        _precio (float): Precio del vehículo
        _estado (str): Estado del vehículo (disponible, vendido, en_mantenimiento)
        _fecha_ingreso (datetime): Fecha de ingreso al sistema
        _kilometraje (int): Kilometraje del vehículo
    """
    
    def __init__(self, id_vehiculo: str, marca: str, modelo: str, año: int, 
                 color: str, precio: float, estado: str = "disponible", 
                 kilometraje: int = 0):
        """
        Inicializa un vehículo con encapsulamiento completo.
        
        Args:
            id_vehiculo (str): Identificador único del vehículo
            marca (str): Marca del vehículo
            modelo (str): Modelo del vehículo
            año (int): Año de fabricación
            color (str): Color del vehículo
            precio (float): Precio del vehículo
            estado (str): Estado del vehículo (disponible, vendido, en_mantenimiento)
            kilometraje (int): Kilometraje del vehículo
        """
        self._id_vehiculo = id_vehiculo
        self._marca = marca
        self._modelo = modelo
        self._año = año
        self._color = color
        self._precio = precio
        self._estado = estado
        self._fecha_ingreso = datetime.now()
        self._kilometraje = kilometraje
    
    # Getters y setters para todos los atributos
    @property
    def id_vehiculo(self) -> str:
        """Obtiene el ID del vehículo"""
        return self._id_vehiculo
    
    @id_vehiculo.setter
    def id_vehiculo(self, valor: str):
        """Establece el ID del vehículo"""
        self._id_vehiculo = valor
    
    @property
    def marca(self) -> str:
        """Obtiene la marca del vehículo"""
        return self._marca
    
    @marca.setter
    def marca(self, valor: str):
        """Establece la marca del vehículo"""
        self._marca = valor
    
    @property
    def modelo(self) -> str:
        """Obtiene el modelo del vehículo"""
        return self._modelo
    
    @modelo.setter
    def modelo(self, valor: str):
        """Establece el modelo del vehículo"""
        self._modelo = valor
    
    @property
    def año(self) -> int:
        """Obtiene el año del vehículo"""
        return self._año
    
    @año.setter
    def año(self, valor: int):
        """Establece el año del vehículo"""
        self._año = valor
    
    @property
    def color(self) -> str:
        """Obtiene el color del vehículo"""
        return self._color
    
    @color.setter
    def color(self, valor: str):
        """Establece el color del vehículo"""
        self._color = valor
    
    @property
    def precio(self) -> float:
        """Obtiene el precio del vehículo"""
        return self._precio
    
    @precio.setter
    def precio(self, valor: float):
        """Establece el precio del vehículo"""
        self._precio = valor
    
    @property
    def estado(self) -> str:
        """Obtiene el estado del vehículo"""
        return self._estado
    
    @estado.setter
    def estado(self, valor: str):
        """Establece el estado del vehículo"""
        self._estado = valor
    
    @property
    def fecha_ingreso(self) -> datetime:
        """Obtiene la fecha de ingreso del vehículo"""
        return self._fecha_ingreso
    
    @property
    def kilometraje(self) -> int:
        """Obtiene el kilometraje del vehículo"""
        return self._kilometraje
    
    @kilometraje.setter
    def kilometraje(self, valor: int):
        """Establece el kilometraje del vehículo"""
        self._kilometraje = valor
    
    @property
    def descripcion_completa(self) -> str:
        """Retorna la descripción completa del vehículo"""
        return f"{self._marca} {self._modelo} {self._año} - {self._color}"
    
    @property
    def precio_formateado(self) -> str:
        """Retorna el precio formateado como string"""
        return f"${self._precio:,.0f}"
    
    @property
    def edad_vehiculo(self) -> int:
        """Calcula la edad del vehículo en años"""
        año_actual = datetime.now().year
        return año_actual - self._año
    
    # Métodos de negocio
    def calcular_depreciacion(self) -> float:
        """
        Calcula la depreciación del vehículo basada en edad y kilometraje.
        
        Returns:
            float: Valor de depreciación en porcentaje
            
        Raises:
            ValueError: Si el año del vehículo es inválido
        """
        if self._año > datetime.now().year:
            raise ValueError("El año del vehículo no puede ser futuro")
        
        # Depreciación por edad (5% por año)
        depreciacion_edad = min(self.edad_vehiculo * 0.05, 0.5)  # Máximo 50%
        
        # Depreciación por kilometraje (1% por cada 10,000 km)
        depreciacion_kilometraje = min(self._kilometraje / 10000 * 0.01, 0.3)  # Máximo 30%
        
        return depreciacion_edad + depreciacion_kilometraje
    
    def calcular_precio_actual(self) -> float:
        """
        Calcula el precio actual considerando la depreciación.
        
        Returns:
            float: Precio actual del vehículo
        """
        depreciacion = self.calcular_depreciacion()
        return self._precio * (1 - depreciacion)
    
    def es_disponible(self) -> bool:
        """
        Verifica si el vehículo está disponible para venta.
        
        Returns:
            bool: True si está disponible, False en caso contrario
        """
        return self._estado == "disponible"
    
    def marcar_vendido(self):
        """Marca el vehículo como vendido"""
        self._estado = "vendido"
    
    def marcar_disponible(self):
        """Marca el vehículo como disponible"""
        self._estado = "disponible"
    
    @abstractmethod
    def get_tipo_vehiculo(self) -> str:
        """Retorna el tipo de vehículo"""
        pass
    
    @abstractmethod
    def get_atributos_especificos(self) -> Dict[str, Any]:
        """Retorna los atributos específicos del tipo de vehículo"""
        pass
    
    def get_imagen_path(self) -> str:
        """Retorna la ruta de la imagen del vehículo"""
        nombre_archivo = f"{self._marca.lower()}_{self._modelo.lower().replace(' ', '_')}.jpg"
        return os.path.join("assets", "images", "vehicles", nombre_archivo)
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convierte el vehículo a diccionario para almacenamiento en Parquet.
        
        Returns:
            Dict[str, Any]: Diccionario con todos los datos del vehículo
        """
        data = {
            'id_vehiculo': str(self._id_vehiculo),
            'marca': str(self._marca),
            'modelo': str(self._modelo),
            'año': int(self._año),
            'color': str(self._color),
            'precio': float(self._precio),
            'estado': str(self._estado),
            'fecha_ingreso': self._fecha_ingreso.strftime('%Y-%m-%d %H:%M:%S'),
            'kilometraje': int(self._kilometraje),
            'tipo_vehiculo': self.get_tipo_vehiculo()
        }
        # Agregar atributos específicos
        atributos_especificos = self.get_atributos_especificos()
        if atributos_especificos:
            data.update(atributos_especificos)
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Vehiculo':
        """
        Crea un vehículo desde un diccionario.
        
        Args:
            data (Dict[str, Any]): Diccionario con los datos del vehículo
            
        Returns:
            Vehiculo: Instancia del vehículo correspondiente
            
        Raises:
            ValueError: Si el tipo de vehículo no es válido
        """
        tipo_vehiculo = data.get('tipo_vehiculo', '')
        
        if tipo_vehiculo == 'automovil':
            return Automovil.from_dict(data)
        elif tipo_vehiculo == 'motocicleta':
            return Motocicleta.from_dict(data)
        elif tipo_vehiculo == 'camion':
            return Camion.from_dict(data)
        else:
            raise ValueError(f"Tipo de vehículo no válido: {tipo_vehiculo}")


class Automovil(Vehiculo):
    """
    Clase para representar automóviles con atributos específicos.
    
    Attributes:
        _puertas (int): Número de puertas del automóvil
        _combustible (str): Tipo de combustible
        _transmision (str): Tipo de transmisión
        _aire_acondicionado (bool): Si tiene aire acondicionado
    """
    
    def __init__(self, id_vehiculo: str, marca: str, modelo: str, año: int, 
                 color: str, precio: float, puertas: int = 4, 
                 combustible: str = "gasolina", transmision: str = "manual",
                 aire_acondicionado: bool = True, estado: str = "disponible", 
                 kilometraje: int = 0):
        """
        Inicializa un automóvil.
        
        Args:
            id_vehiculo (str): Identificador único del vehículo
            marca (str): Marca del automóvil
            modelo (str): Modelo del automóvil
            año (int): Año de fabricación
            color (str): Color del automóvil
            precio (float): Precio del automóvil
            puertas (int): Número de puertas
            combustible (str): Tipo de combustible
            transmision (str): Tipo de transmisión
            aire_acondicionado (bool): Si tiene aire acondicionado
            estado (str): Estado del vehículo
            kilometraje (int): Kilometraje del vehículo
        """
        super().__init__(id_vehiculo, marca, modelo, año, color, precio, estado, kilometraje)
        self._puertas = puertas
        self._combustible = combustible
        self._transmision = transmision
        self._aire_acondicionado = aire_acondicionado
    
    # Getters y setters específicos
    @property
    def puertas(self) -> int:
        """Obtiene el número de puertas"""
        return self._puertas
    
    @puertas.setter
    def puertas(self, valor: int):
        """Establece el número de puertas"""
        self._puertas = valor
    
    @property
    def combustible(self) -> str:
        """Obtiene el tipo de combustible"""
        return self._combustible
    
    @combustible.setter
    def combustible(self, valor: str):
        """Establece el tipo de combustible"""
        self._combustible = valor
    
    @property
    def transmision(self) -> str:
        """Obtiene el tipo de transmisión"""
        return self._transmision
    
    @transmision.setter
    def transmision(self, valor: str):
        """Establece el tipo de transmisión"""
        self._transmision = valor
    
    @property
    def aire_acondicionado(self) -> bool:
        """Obtiene si tiene aire acondicionado"""
        return self._aire_acondicionado
    
    @aire_acondicionado.setter
    def aire_acondicionado(self, valor: bool):
        """Establece si tiene aire acondicionado"""
        self._aire_acondicionado = valor
    
    def get_tipo_vehiculo(self) -> str:
        """Retorna el tipo de vehículo"""
        return "automovil"
    
    def get_atributos_especificos(self) -> Dict[str, Any]:
        """Retorna los atributos específicos del automóvil"""
        return {
            'puertas': int(self._puertas),
            'combustible': self._combustible,
            'transmision': self._transmision,
            'aire_acondicionado': bool(self._aire_acondicionado)
        }
    
    def calcular_consumo_combustible(self) -> float:
        """
        Calcula el consumo de combustible estimado.
        
        Returns:
            float: Consumo en litros por 100 km
        """
        # Consumo base según combustible
        consumos = {
            'gasolina': 8.5,
            'diesel': 6.0,
            'eléctrico': 0.0,
            'híbrido': 4.5
        }
        return consumos.get(self._combustible.lower(), 8.0)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Automovil':
        """Crea un automóvil desde un diccionario"""
        return cls(
            id_vehiculo=data['id_vehiculo'],
            marca=data['marca'],
            modelo=data['modelo'],
            año=int(data['año']),
            color=data['color'],
            precio=float(data['precio']),
            puertas=int(float(data.get('puertas', 4))),
            combustible=data.get('combustible', 'gasolina'),
            transmision=data.get('transmision', 'manual'),
            aire_acondicionado=data.get('aire_acondicionado', True),
            estado=data.get('estado', 'disponible'),
            kilometraje=int(float(data.get('kilometraje', 0)))
        )


class Motocicleta(Vehiculo):
    """
    Clase para representar motocicletas con atributos específicos.
    
    Attributes:
        _cilindrada (int): Cilindrada en cc
        _manubrio (str): Tipo de manubrio
        _tipo_moto (str): Tipo de motocicleta (deportiva, touring, etc.)
        _capacidad_tanque (float): Capacidad del tanque en litros
    """
    
    def __init__(self, id_vehiculo: str, marca: str, modelo: str, año: int, 
                 color: str, precio: float, cilindrada: int = 0, 
                 manubrio: str = "estándar", tipo_moto: str = "deportiva",
                 capacidad_tanque: float = 15.0, estado: str = "disponible", 
                 kilometraje: int = 0):
        """
        Inicializa una motocicleta.
        
        Args:
            id_vehiculo (str): Identificador único del vehículo
            marca (str): Marca de la motocicleta
            modelo (str): Modelo de la motocicleta
            año (int): Año de fabricación
            color (str): Color de la motocicleta
            precio (float): Precio de la motocicleta
            cilindrada (int): Cilindrada en cc
            manubrio (str): Tipo de manubrio
            tipo_moto (str): Tipo de motocicleta
            capacidad_tanque (float): Capacidad del tanque en litros
            estado (str): Estado del vehículo
            kilometraje (int): Kilometraje del vehículo
        """
        super().__init__(id_vehiculo, marca, modelo, año, color, precio, estado, kilometraje)
        self._cilindrada = cilindrada
        self._manubrio = manubrio
        self._tipo_moto = tipo_moto
        self._capacidad_tanque = capacidad_tanque
    
    # Getters y setters específicos
    @property
    def cilindrada(self) -> int:
        """Obtiene la cilindrada"""
        return self._cilindrada
    
    @cilindrada.setter
    def cilindrada(self, valor: int):
        """Establece la cilindrada"""
        self._cilindrada = valor
    
    @property
    def manubrio(self) -> str:
        """Obtiene el tipo de manubrio"""
        return self._manubrio
    
    @manubrio.setter
    def manubrio(self, valor: str):
        """Establece el tipo de manubrio"""
        self._manubrio = valor
    
    @property
    def tipo_moto(self) -> str:
        """Obtiene el tipo de motocicleta"""
        return self._tipo_moto
    
    @tipo_moto.setter
    def tipo_moto(self, valor: str):
        """Establece el tipo de motocicleta"""
        self._tipo_moto = valor
    
    @property
    def capacidad_tanque(self) -> float:
        """Obtiene la capacidad del tanque"""
        return self._capacidad_tanque
    
    @capacidad_tanque.setter
    def capacidad_tanque(self, valor: float):
        """Establece la capacidad del tanque"""
        self._capacidad_tanque = valor
    
    def get_tipo_vehiculo(self) -> str:
        """Retorna el tipo de vehículo"""
        return "motocicleta"
    
    def get_atributos_especificos(self) -> Dict[str, Any]:
        """Retorna los atributos específicos de la motocicleta"""
        return {
            'cilindrada': int(self._cilindrada),
            'manubrio': self._manubrio,
            'tipo_moto': self._tipo_moto,
            'capacidad_tanque': float(self._capacidad_tanque)
        }
    
    def calcular_autonomia(self) -> float:
        """
        Calcula la autonomía estimada de la motocicleta.
        
        Returns:
            float: Autonomía en kilómetros
        """
        # Consumo promedio de motocicletas: 3-5 litros por 100 km
        consumo_promedio = 4.0
        return (self._capacidad_tanque / consumo_promedio) * 100
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Motocicleta':
        """Crea una motocicleta desde un diccionario"""
        return cls(
            id_vehiculo=data['id_vehiculo'],
            marca=data['marca'],
            modelo=data['modelo'],
            año=int(data['año']),
            color=data['color'],
            precio=float(data['precio']),
            cilindrada=int(float(data.get('cilindrada', 0))),
            manubrio=data.get('manubrio', 'estándar'),
            tipo_moto=data.get('tipo_moto', 'deportiva'),
            capacidad_tanque=float(data.get('capacidad_tanque', 15.0)),
            estado=data.get('estado', 'disponible'),
            kilometraje=int(float(data.get('kilometraje', 0)))
        )


class Camion(Vehiculo):
    """
    Clase para representar camiones con atributos específicos.
    
    Attributes:
        _carga_kg (int): Capacidad de carga en kilogramos
        _ejes (int): Número de ejes
        _tipo_camion (str): Tipo de camión
        _altura_maxima (float): Altura máxima en metros
    """
    
    def __init__(self, id_vehiculo: str, marca: str, modelo: str, año: int, 
                 color: str, precio: float, carga_kg: int = 0, ejes: int = 2,
                 tipo_camion: str = "volquete", altura_maxima: float = 4.0,
                 estado: str = "disponible", kilometraje: int = 0):
        """
        Inicializa un camión.
        
        Args:
            id_vehiculo (str): Identificador único del vehículo
            marca (str): Marca del camión
            modelo (str): Modelo del camión
            año (int): Año de fabricación
            color (str): Color del camión
            precio (float): Precio del camión
            carga_kg (int): Capacidad de carga en kilogramos
            ejes (int): Número de ejes
            tipo_camion (str): Tipo de camión
            altura_maxima (float): Altura máxima en metros
            estado (str): Estado del vehículo
            kilometraje (int): Kilometraje del vehículo
        """
        super().__init__(id_vehiculo, marca, modelo, año, color, precio, estado, kilometraje)
        self._carga_kg = carga_kg
        self._ejes = ejes
        self._tipo_camion = tipo_camion
        self._altura_maxima = altura_maxima
    
    # Getters y setters específicos
    @property
    def carga_kg(self) -> int:
        """Obtiene la capacidad de carga"""
        return self._carga_kg
    
    @carga_kg.setter
    def carga_kg(self, valor: int):
        """Establece la capacidad de carga"""
        self._carga_kg = valor
    
    @property
    def ejes(self) -> int:
        """Obtiene el número de ejes"""
        return self._ejes
    
    @ejes.setter
    def ejes(self, valor: int):
        """Establece el número de ejes"""
        self._ejes = valor
    
    @property
    def tipo_camion(self) -> str:
        """Obtiene el tipo de camión"""
        return self._tipo_camion
    
    @tipo_camion.setter
    def tipo_camion(self, valor: str):
        """Establece el tipo de camión"""
        self._tipo_camion = valor
    
    @property
    def altura_maxima(self) -> float:
        """Obtiene la altura máxima"""
        return self._altura_maxima
    
    @altura_maxima.setter
    def altura_maxima(self, valor: float):
        """Establece la altura máxima"""
        self._altura_maxima = valor
    
    def get_tipo_vehiculo(self) -> str:
        """Retorna el tipo de vehículo"""
        return "camion"
    
    def get_atributos_especificos(self) -> Dict[str, Any]:
        """Retorna los atributos específicos del camión"""
        return {
            'carga_kg': int(self._carga_kg),
            'ejes': int(self._ejes),
            'tipo_camion': self._tipo_camion,
            'altura_maxima': float(self._altura_maxima)
        }
    
    def calcular_consumo_combustible(self) -> float:
        """
        Calcula el consumo de combustible estimado para camiones.
        
        Returns:
            float: Consumo en litros por 100 km
        """
        # Consumo base para camiones: 25-35 litros por 100 km
        consumo_base = 30.0
        
        # Ajuste por capacidad de carga
        factor_carga = 1 + (self._carga_kg / 10000) * 0.5
        
        return consumo_base * factor_carga
    
    def puede_transportar_carga(self, peso_carga: float) -> bool:
        """
        Verifica si el camión puede transportar una carga específica.
        
        Args:
            peso_carga (float): Peso de la carga en kg
            
        Returns:
            bool: True si puede transportar la carga
        """
        return peso_carga <= self._carga_kg
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Camion':
        """Crea un camión desde un diccionario"""
        return cls(
            id_vehiculo=data['id_vehiculo'],
            marca=data['marca'],
            modelo=data['modelo'],
            año=int(data['año']),
            color=data['color'],
            precio=float(data['precio']),
            carga_kg=int(float(data.get('carga_kg', 0))),
            ejes=int(float(data.get('ejes', 2))),
            tipo_camion=data.get('tipo_camion', 'volquete'),
            altura_maxima=float(data.get('altura_maxima', 4.0)),
            estado=data.get('estado', 'disponible'),
            kilometraje=int(float(data.get('kilometraje', 0)))
        ) 