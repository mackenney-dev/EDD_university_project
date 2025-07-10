"""
Clase principal Concesionaria que orquesta toda la lógica de negocio
"""

from typing import List, Dict, Optional, Union
from datetime import datetime
import uuid

from .persona import Cliente, Empleado, Administrador
from .vehiculo import Vehiculo, Automovil, Motocicleta, Camion
from .transaccion import Transaccion

class Concesionaria:
    """Clase principal que maneja toda la lógica de la concesionaria"""
    
    def __init__(self):
        """Inicializa la concesionaria"""
        self.clientes: Dict[Union[str, int], Cliente] = {}
        self.empleados: Dict[Union[str, int], Empleado] = {}
        self.administradores: Dict[Union[str, int], Administrador] = {}
        self.vehiculos: Dict[str, Vehiculo] = {}
        self.transacciones: List[Transaccion] = []
        self.usuario_actual = None
    
    # Métodos de gestión de usuarios
    def agregar_cliente(self, cliente: Cliente) -> bool:
        """Agrega un cliente a la concesionaria"""
        if cliente.id_persona not in self.clientes:
            self.clientes[cliente.id_persona] = cliente
            return True
        return False
    
    def agregar_empleado(self, empleado: Empleado) -> bool:
        """Agrega un empleado a la concesionaria"""
        if empleado.id_persona not in self.empleados:
            self.empleados[empleado.id_persona] = empleado
            return True
        return False
    
    def agregar_administrador(self, administrador: Administrador) -> bool:
        """Agrega un administrador a la concesionaria"""
        if administrador.id_persona not in self.administradores:
            self.administradores[administrador.id_persona] = administrador
            return True
        return False
    
    def agregar_vehiculo(self, vehiculo: Vehiculo) -> bool:
        """Agrega un vehículo al catálogo"""
        if vehiculo.id_vehiculo not in self.vehiculos:
            self.vehiculos[vehiculo.id_vehiculo] = vehiculo
            return True
        return False
    
    def agregar_transaccion(self, transaccion: Transaccion) -> bool:
        """Agrega una transacción al historial"""
        self.transacciones.append(transaccion)
        
        # Actualizar estado del vehículo
        if transaccion.id_vehiculo in self.vehiculos:
            self.vehiculos[transaccion.id_vehiculo].estado = "vendido"
        
        # Actualizar historiales de usuarios
        if transaccion.tipo == "compra":
            if transaccion.id_cliente in self.clientes:
                self.clientes[transaccion.id_cliente].agregar_compra(transaccion)
        elif transaccion.tipo == "venta":
            if transaccion.id_empleado in self.empleados:
                self.empleados[transaccion.id_empleado].agregar_venta(transaccion)
        
        return True
    
    # Métodos de autenticación
    def autenticar_usuario(self, id_usuario: str) -> Optional[object]:
        """Autentica un usuario por ID y retorna el objeto correspondiente"""
        # Intentar con string primero
        if id_usuario.startswith('1'):
            usuario = self.clientes.get(id_usuario)
            if usuario:
                return usuario
            # Si no encuentra, intentar con entero
            try:
                id_int = int(id_usuario)
                return self.clientes.get(id_int)
            except ValueError:
                pass
        elif id_usuario.startswith('2'):
            usuario = self.empleados.get(id_usuario)
            if usuario:
                return usuario
            # Si no encuentra, intentar con entero
            try:
                id_int = int(id_usuario)
                return self.empleados.get(id_int)
            except ValueError:
                pass
        elif id_usuario.startswith('3'):
            usuario = self.administradores.get(id_usuario)
            if usuario:
                return usuario
            # Si no encuentra, intentar con entero
            try:
                id_int = int(id_usuario)
                return self.administradores.get(id_int)
            except ValueError:
                pass
        return None
    
    def set_usuario_actual(self, usuario):
        """Establece el usuario actualmente logueado"""
        self.usuario_actual = usuario
    
    def get_usuario_actual(self):
        """Retorna el usuario actualmente logueado"""
        return self.usuario_actual
    
    # Métodos de consulta de vehículos
    def get_vehiculos_disponibles(self) -> List[Vehiculo]:
        """Retorna todos los vehículos disponibles"""
        return [v for v in self.vehiculos.values() if v.estado == "disponible"]
    
    def filtrar_vehiculos(self, filtros: Dict) -> List[Vehiculo]:
        """Filtra vehículos según criterios especificados"""
        vehiculos = self.get_vehiculos_disponibles()
        
        for vehiculo in vehiculos[:]:  # Copia para iterar
            # Filtros básicos
            if filtros.get('marca') and vehiculo.marca.lower() != filtros['marca'].lower():
                vehiculos.remove(vehiculo)
                continue
                
            if filtros.get('modelo') and vehiculo.modelo.lower() != filtros['modelo'].lower():
                vehiculos.remove(vehiculo)
                continue
                
            if filtros.get('año') and vehiculo.año != int(filtros['año']):
                vehiculos.remove(vehiculo)
                continue
                
            if filtros.get('color') and vehiculo.color.lower() != filtros['color'].lower():
                vehiculos.remove(vehiculo)
                continue
                
            if filtros.get('precio_min') and vehiculo.precio < float(filtros['precio_min']):
                vehiculos.remove(vehiculo)
                continue
                
            if filtros.get('precio_max') and vehiculo.precio > float(filtros['precio_max']):
                vehiculos.remove(vehiculo)
                continue
                
            if filtros.get('tipo_vehiculo') and vehiculo.get_tipo_vehiculo() != filtros['tipo_vehiculo']:
                vehiculos.remove(vehiculo)
                continue
            
            # Filtros específicos por tipo
            if isinstance(vehiculo, Automovil):
                if filtros.get('puertas') and vehiculo.puertas != int(filtros['puertas']):
                    vehiculos.remove(vehiculo)
                    continue
                if filtros.get('combustible') and vehiculo.combustible.lower() != filtros['combustible'].lower():
                    vehiculos.remove(vehiculo)
                    continue
                    
            elif isinstance(vehiculo, Motocicleta):
                if filtros.get('cilindrada') and vehiculo.cilindrada != int(filtros['cilindrada']):
                    vehiculos.remove(vehiculo)
                    continue
                    
            elif isinstance(vehiculo, Camion):
                if filtros.get('carga_kg') and vehiculo.carga_kg != int(filtros['carga_kg']):
                    vehiculos.remove(vehiculo)
                    continue
                if filtros.get('ejes') and vehiculo.ejes != int(filtros['ejes']):
                    vehiculos.remove(vehiculo)
                    continue
        
        return vehiculos
    
    def buscar_vehiculo(self, termino: str) -> List[Vehiculo]:
        """Busca vehículos por término (marca o modelo)"""
        termino = termino.lower()
        vehiculos = self.get_vehiculos_disponibles()
        return [v for v in vehiculos if termino in v.marca.lower() or termino in v.modelo.lower()]
    
    # Métodos de transacciones
    def realizar_compra(self, id_vehiculo: str, id_cliente: str, id_empleado: Optional[str] = None) -> Optional[Transaccion]:
        """Realiza una compra de vehículo"""
        if id_vehiculo not in self.vehiculos:
            return None
        
        vehiculo = self.vehiculos[id_vehiculo]
        if vehiculo.estado != "disponible":
            return None
        
        # Crear transacción
        tipo_vehiculo = vehiculo.get_tipo_vehiculo()
        if not tipo_vehiculo:
            return None
            
        transaccion = Transaccion(
            id_transaccion=f"TXN{str(uuid.uuid4())[:8].upper()}",
            fecha=datetime.now(),
            tipo="compra",
            id_vehiculo=id_vehiculo,
            tipo_vehiculo=tipo_vehiculo,
            id_cliente=id_cliente,
            id_empleado=id_empleado,
            monto=vehiculo.precio,
            comision=vehiculo.precio * 0.05 if id_empleado else 0.0  # 5% comisión
        )
        
        self.agregar_transaccion(transaccion)
        return transaccion
    
    def realizar_venta(self, id_vehiculo: str, id_cliente: str, id_empleado: str) -> Optional[Transaccion]:
        """Realiza una venta de vehículo (alias de realizar_compra)"""
        return self.realizar_compra(id_vehiculo, id_cliente, id_empleado)
    
    # Métodos de consulta de transacciones
    def get_transacciones_cliente(self, id_cliente: str) -> List[Transaccion]:
        """Retorna las transacciones de un cliente específico"""
        return [t for t in self.transacciones if t.id_cliente == id_cliente]
    
    def get_transacciones_empleado(self, id_empleado: str) -> List[Transaccion]:
        """Retorna las transacciones de un empleado específico"""
        return [t for t in self.transacciones if t.id_empleado == id_empleado]
    
    def get_transacciones_filtradas(self, filtros: Dict) -> List[Transaccion]:
        """Filtra transacciones según criterios"""
        transacciones = self.transacciones.copy()
        
        for transaccion in transacciones[:]:
            if filtros.get('tipo') and transaccion.tipo != filtros['tipo']:
                transacciones.remove(transaccion)
                continue
                
            if filtros.get('id_cliente') and transaccion.id_cliente != filtros['id_cliente']:
                transacciones.remove(transaccion)
                continue
                
            if filtros.get('id_empleado') and transaccion.id_empleado != filtros['id_empleado']:
                transacciones.remove(transaccion)
                continue
                
            if filtros.get('fecha_desde'):
                fecha_desde = datetime.strptime(filtros['fecha_desde'], '%Y-%m-%d')
                if transaccion.fecha.date() < fecha_desde.date():
                    transacciones.remove(transaccion)
                    continue
                    
            if filtros.get('fecha_hasta'):
                fecha_hasta = datetime.strptime(filtros['fecha_hasta'], '%Y-%m-%d')
                if transaccion.fecha.date() > fecha_hasta.date():
                    transacciones.remove(transaccion)
                    continue
        
        return transacciones
    
    # Métodos de estadísticas y KPIs
    def get_estadisticas_generales(self) -> Dict:
        """Retorna estadísticas generales de la concesionaria"""
        total_vehiculos = len(self.vehiculos)
        vehiculos_disponibles = len(self.get_vehiculos_disponibles())
        vehiculos_vendidos = total_vehiculos - vehiculos_disponibles
        
        total_ventas = sum(t.monto for t in self.transacciones if t.tipo == "compra")
        total_comisiones = sum(t.comision for t in self.transacciones)
        
        return {
            'total_vehiculos': total_vehiculos,
            'vehiculos_disponibles': vehiculos_disponibles,
            'vehiculos_vendidos': vehiculos_vendidos,
            'total_ventas': total_ventas,
            'total_comisiones': total_comisiones,
            'total_transacciones': len(self.transacciones)
        }
    
    def get_ventas_por_mes(self) -> Dict:
        """Retorna ventas agrupadas por mes"""
        ventas_por_mes = {}
        for transaccion in self.transacciones:
            if transaccion.tipo == "compra":
                mes = transaccion.fecha.strftime('%Y-%m')
                if mes not in ventas_por_mes:
                    ventas_por_mes[mes] = 0
                ventas_por_mes[mes] += transaccion.monto
        return ventas_por_mes
    
    def get_vehiculos_por_tipo(self) -> Dict:
        """Retorna cantidad de vehículos por tipo"""
        tipos = {}
        for vehiculo in self.vehiculos.values():
            tipo = vehiculo.get_tipo_vehiculo()
            tipos[tipo] = tipos.get(tipo, 0) + 1
        return tipos 