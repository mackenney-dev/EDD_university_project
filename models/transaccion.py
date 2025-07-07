"""
Modelo de Transacción para registrar compras y ventas
"""

from datetime import datetime
from typing import Optional

class Transaccion:
    """Clase para representar transacciones de compra/venta"""
    
    def __init__(self, id_transaccion: str, fecha: datetime, tipo: str, 
                 id_vehiculo: str, tipo_vehiculo: str, id_cliente: str, 
                 id_empleado: Optional[str], monto: float, comision: float = 0.0):
        """
        Inicializa una transacción
        
        Args:
            id_transaccion (str): Identificador único de la transacción
            fecha (datetime): Fecha y hora de la transacción
            tipo (str): Tipo de transacción ('compra' o 'venta')
            id_vehiculo (str): ID del vehículo involucrado
            tipo_vehiculo (str): Tipo de vehículo
            id_cliente (str): ID del cliente
            id_empleado (str): ID del empleado (opcional para compras)
            monto (float): Monto de la transacción
            comision (float): Comisión del empleado (solo para ventas)
        """
        self.id_transaccion = id_transaccion
        self.fecha = fecha
        self.tipo = tipo
        self.id_vehiculo = id_vehiculo
        self.tipo_vehiculo = tipo_vehiculo
        self.id_cliente = id_cliente
        self.id_empleado = id_empleado
        self.monto = monto
        self.comision = comision
    
    @property
    def fecha_formateada(self):
        """Retorna la fecha formateada como string"""
        return self.fecha.strftime('%d/%m/%Y %H:%M')
    
    @property
    def monto_formateado(self):
        """Retorna el monto formateado como string"""
        return f"${self.monto:,.0f}"
    
    @property
    def comision_formateada(self):
        """Retorna la comisión formateada como string"""
        return f"${self.comision:,.0f}"
    
    def to_dict(self):
        """Convierte la transacción a diccionario para CSV"""
        return {
            'id_transaccion': self.id_transaccion,
            'fecha': self.fecha.strftime('%Y-%m-%d %H:%M:%S'),
            'tipo': self.tipo,
            'id_vehiculo': self.id_vehiculo,
            'tipo_vehiculo': self.tipo_vehiculo,
            'id_cliente': self.id_cliente,
            'id_empleado': self.id_empleado or '',
            'monto': self.monto,
            'comision': self.comision
        }
    
    @classmethod
    def from_dict(cls, data):
        """Crea una transacción desde un diccionario"""
        fecha = datetime.strptime(data['fecha'], '%Y-%m-%d %H:%M:%S')
        return cls(
            id_transaccion=data['id_transaccion'],
            fecha=fecha,
            tipo=data['tipo'],
            id_vehiculo=data['id_vehiculo'],
            tipo_vehiculo=data['tipo_vehiculo'],
            id_cliente=data['id_cliente'],
            id_empleado=data.get('id_empleado', ''),
            monto=float(data['monto']),
            comision=float(data.get('comision', 0.0))
        )
    
    def __str__(self):
        """Representación string de la transacción"""
        return f"{self.tipo.title()} - {self.id_vehiculo} - {self.monto_formateado}" 