"""
Modelo de Vehículo y sus clases heredadas
"""

from abc import ABC, abstractmethod
import os

class Vehiculo(ABC):
    """Clase base abstracta para todos los vehículos"""
    
    def __init__(self, id_vehiculo, marca, modelo, año, color, precio, estado="disponible"):
        """
        Inicializa un vehículo
        
        Args:
            id_vehiculo (str): Identificador único del vehículo
            marca (str): Marca del vehículo
            modelo (str): Modelo del vehículo
            año (int): Año de fabricación
            color (str): Color del vehículo
            precio (float): Precio del vehículo
            estado (str): Estado del vehículo (disponible, vendido, en_mantenimiento)
        """
        self.id_vehiculo = id_vehiculo
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.color = color
        self.precio = precio
        self.estado = estado
    
    @property
    def descripcion_completa(self):
        """Retorna la descripción completa del vehículo"""
        return f"{self.marca} {self.modelo} {self.año} - {self.color}"
    
    @property
    def precio_formateado(self):
        """Retorna el precio formateado como string"""
        return f"${self.precio:,.0f}"
    
    @abstractmethod
    def get_tipo_vehiculo(self):
        """Retorna el tipo de vehículo"""
        pass
    
    @abstractmethod
    def get_atributos_especificos(self):
        """Retorna los atributos específicos del tipo de vehículo"""
        pass
    
    def get_imagen_path(self):
        """Retorna la ruta de la imagen del vehículo"""
        # Crear nombre de archivo basado en marca y modelo
        nombre_archivo = f"{self.marca.lower()}_{self.modelo.lower().replace(' ', '_')}.jpg"
        return os.path.join("assets", "images", "vehicles", nombre_archivo)
    
    def to_dict(self):
        """Convierte el vehículo a diccionario para CSV"""
        data = {
            'id_vehiculo': self.id_vehiculo,
            'marca': self.marca,
            'modelo': self.modelo,
            'año': self.año,
            'color': self.color,
            'precio': self.precio,
            'estado': self.estado,
            'tipo_vehiculo': self.get_tipo_vehiculo()
        }
        # Agregar atributos específicos
        atributos_especificos = self.get_atributos_especificos()
        if atributos_especificos:
            data.update(atributos_especificos)
        return data
    
    @classmethod
    def from_dict(cls, data):
        """Crea un vehículo desde un diccionario"""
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
    """Clase para representar automóviles"""
    
    def __init__(self, id_vehiculo, marca, modelo, año, color, precio, 
                 puertas=4, combustible="gasolina", estado="disponible"):
        """
        Inicializa un automóvil
        
        Args:
            puertas (int): Número de puertas
            combustible (str): Tipo de combustible
        """
        super().__init__(id_vehiculo, marca, modelo, año, color, precio, estado)
        self.puertas = puertas
        self.combustible = combustible
    
    def get_tipo_vehiculo(self):
        """Retorna el tipo de vehículo"""
        return "automovil"
    
    def get_atributos_especificos(self):
        """Retorna los atributos específicos del automóvil"""
        return {
            'puertas': self.puertas,
            'combustible': self.combustible
        }
    
    @classmethod
    def from_dict(cls, data):
        """Crea un automóvil desde un diccionario"""
        return cls(
            id_vehiculo=data['id_vehiculo'],
            marca=data['marca'],
            modelo=data['modelo'],
            año=int(data['año']),
            color=data['color'],
            precio=float(data['precio']),
            puertas=int(data.get('puertas', 4)),
            combustible=data.get('combustible', 'gasolina'),
            estado=data.get('estado', 'disponible')
        )


class Motocicleta(Vehiculo):
    """Clase para representar motocicletas"""
    
    def __init__(self, id_vehiculo, marca, modelo, año, color, precio, 
                 cilindrada=0, estado="disponible"):
        """
        Inicializa una motocicleta
        
        Args:
            cilindrada (int): Cilindrada en cc
        """
        super().__init__(id_vehiculo, marca, modelo, año, color, precio, estado)
        self.cilindrada = cilindrada
    
    def get_tipo_vehiculo(self):
        """Retorna el tipo de vehículo"""
        return "motocicleta"
    
    def get_atributos_especificos(self):
        """Retorna los atributos específicos de la motocicleta"""
        return {
            'cilindrada': self.cilindrada
        }
    
    @classmethod
    def from_dict(cls, data):
        """Crea una motocicleta desde un diccionario"""
        return cls(
            id_vehiculo=data['id_vehiculo'],
            marca=data['marca'],
            modelo=data['modelo'],
            año=int(data['año']),
            color=data['color'],
            precio=float(data['precio']),
            cilindrada=int(data.get('cilindrada', 0)),
            estado=data.get('estado', 'disponible')
        )


class Camion(Vehiculo):
    """Clase para representar camiones"""
    
    def __init__(self, id_vehiculo, marca, modelo, año, color, precio, 
                 carga_kg=0, ejes=2, estado="disponible"):
        """
        Inicializa un camión
        
        Args:
            carga_kg (int): Capacidad de carga en kilogramos
            ejes (int): Número de ejes
        """
        super().__init__(id_vehiculo, marca, modelo, año, color, precio, estado)
        self.carga_kg = carga_kg
        self.ejes = ejes
    
    def get_tipo_vehiculo(self):
        """Retorna el tipo de vehículo"""
        return "camion"
    
    def get_atributos_especificos(self):
        """Retorna los atributos específicos del camión"""
        return {
            'carga_kg': self.carga_kg,
            'ejes': self.ejes
        }
    
    @classmethod
    def from_dict(cls, data):
        """Crea un camión desde un diccionario"""
        return cls(
            id_vehiculo=data['id_vehiculo'],
            marca=data['marca'],
            modelo=data['modelo'],
            año=int(data['año']),
            color=data['color'],
            precio=float(data['precio']),
            carga_kg=int(data.get('carga_kg', 0)),
            ejes=int(data.get('ejes', 2)),
            estado=data.get('estado', 'disponible')
        ) 