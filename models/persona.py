"""
Modelo de Persona y sus clases heredadas
"""

from abc import ABC, abstractmethod
from datetime import datetime

class Persona(ABC):
    """Clase base abstracta para todas las personas del sistema"""
    
    def __init__(self, id_persona, nombre, apellido, email, telefono):
        """
        Inicializa una persona
        
        Args:
            id_persona (str): Identificador único
            nombre (str): Nombre de la persona
            apellido (str): Apellido de la persona
            email (str): Email de contacto
            telefono (str): Teléfono de contacto
        """
        self.id_persona = id_persona
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.telefono = telefono
        self.fecha_registro = datetime.now()
    
    @property
    def nombre_completo(self):
        """Retorna el nombre completo"""
        return f"{self.nombre} {self.apellido}"
    
    @abstractmethod
    def get_tipo_usuario(self):
        """Retorna el tipo de usuario"""
        pass
    
    def to_dict(self):
        """Convierte la persona a diccionario para CSV"""
        return {
            'id_persona': self.id_persona,
            'nombre': self.nombre,
            'apellido': self.apellido,
            'email': self.email,
            'telefono': self.telefono,
            'tipo_usuario': self.get_tipo_usuario(),
            'fecha_registro': self.fecha_registro.strftime('%Y-%m-%d %H:%M:%S')
        }
    
    @classmethod
    def from_dict(cls, data):
        """Crea una persona desde un diccionario"""
        tipo_usuario = data.get('tipo_usuario', '')
        
        if tipo_usuario == 'cliente':
            return Cliente.from_dict(data)
        elif tipo_usuario == 'empleado':
            return Empleado.from_dict(data)
        elif tipo_usuario == 'administrador':
            return Administrador.from_dict(data)
        else:
            raise ValueError(f"Tipo de usuario no válido: {tipo_usuario}")


class Cliente(Persona):
    """Clase para representar clientes"""
    
    def __init__(self, id_persona, nombre, apellido, email, telefono, direccion=""):
        """
        Inicializa un cliente
        
        Args:
            id_persona (str): ID que debe comenzar con '1'
            direccion (str): Dirección del cliente
        """
        super().__init__(id_persona, nombre, apellido, email, telefono)
        self.direccion = direccion
        self.historial_compras = []
    
    def get_tipo_usuario(self):
        """Retorna el tipo de usuario"""
        return "cliente"
    
    def agregar_compra(self, transaccion):
        """Agrega una compra al historial"""
        self.historial_compras.append(transaccion)
    
    def to_dict(self):
        """Convierte el cliente a diccionario"""
        data = super().to_dict()
        data['direccion'] = self.direccion
        return data
    
    @classmethod
    def from_dict(cls, data):
        """Crea un cliente desde un diccionario"""
        return cls(
            id_persona=data['id_persona'],
            nombre=data['nombre'],
            apellido=data['apellido'],
            email=data['email'],
            telefono=data['telefono'],
            direccion=data.get('direccion', '')
        )


class Empleado(Persona):
    """Clase para representar empleados"""
    
    def __init__(self, id_persona, nombre, apellido, email, telefono, cargo="Vendedor"):
        """
        Inicializa un empleado
        
        Args:
            id_persona (str): ID que debe comenzar con '2'
            cargo (str): Cargo del empleado
        """
        super().__init__(id_persona, nombre, apellido, email, telefono)
        self.cargo = cargo
        self.historial_ventas = []
        self.comision_total = 0.0
    
    def get_tipo_usuario(self):
        """Retorna el tipo de usuario"""
        return "empleado"
    
    def agregar_venta(self, transaccion):
        """Agrega una venta al historial"""
        self.historial_ventas.append(transaccion)
        self.comision_total += transaccion.comision
    
    def to_dict(self):
        """Convierte el empleado a diccionario"""
        data = super().to_dict()
        data['cargo'] = self.cargo
        data['comision_total'] = self.comision_total
        return data
    
    @classmethod
    def from_dict(cls, data):
        """Crea un empleado desde un diccionario"""
        return cls(
            id_persona=data['id_persona'],
            nombre=data['nombre'],
            apellido=data['apellido'],
            email=data['email'],
            telefono=data['telefono'],
            cargo=data.get('cargo', 'Vendedor')
        )


class Administrador(Persona):
    """Clase para representar administradores"""
    
    def __init__(self, id_persona, nombre, apellido, email, telefono, nivel_acceso="completo"):
        """
        Inicializa un administrador
        
        Args:
            id_persona (str): ID que debe comenzar con '3'
            nivel_acceso (str): Nivel de acceso del administrador
        """
        super().__init__(id_persona, nombre, apellido, email, telefono)
        self.nivel_acceso = nivel_acceso
    
    def get_tipo_usuario(self):
        """Retorna el tipo de usuario"""
        return "administrador"
    
    def to_dict(self):
        """Convierte el administrador a diccionario"""
        data = super().to_dict()
        data['nivel_acceso'] = self.nivel_acceso
        return data
    
    @classmethod
    def from_dict(cls, data):
        """Crea un administrador desde un diccionario"""
        return cls(
            id_persona=data['id_persona'],
            nombre=data['nombre'],
            apellido=data['apellido'],
            email=data['email'],
            telefono=data['telefono'],
            nivel_acceso=data.get('nivel_acceso', 'completo')
        ) 