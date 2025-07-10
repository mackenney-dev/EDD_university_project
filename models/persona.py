"""
Modelo de Persona y sus clases heredadas con encapsulamiento completo
"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict, Any, Optional

class Persona(ABC):
    """
    Clase base abstracta para todas las personas del sistema con encapsulamiento completo.
    
    Esta clase implementa encapsulamiento completo con atributos privados
    y métodos públicos para acceder y modificar los datos.
    
    Attributes:
        _id_persona (str): Identificador único de la persona
        _nombre (str): Nombre de la persona
        _apellido (str): Apellido de la persona
        _email (str): Email de contacto
        _telefono (str): Teléfono de contacto
        _fecha_registro (datetime): Fecha de registro en el sistema
        _activo (bool): Estado activo de la persona
    """
    
    def __init__(self, id_persona: str, nombre: str, apellido: str, 
                 email: str, telefono: str):
        """
        Inicializa una persona con encapsulamiento completo.
        
        Args:
            id_persona (str): Identificador único de la persona
            nombre (str): Nombre de la persona
            apellido (str): Apellido de la persona
            email (str): Email de contacto
            telefono (str): Teléfono de contacto
        """
        self._id_persona = id_persona
        self._nombre = nombre
        self._apellido = apellido
        self._email = email
        self._telefono = telefono
        self._fecha_registro = datetime.now()
        self._activo = True
    
    # Getters y setters para todos los atributos
    @property
    def id_persona(self) -> str:
        """Obtiene el ID de la persona"""
        return self._id_persona
    
    @id_persona.setter
    def id_persona(self, valor: str):
        """Establece el ID de la persona"""
        self._id_persona = valor
    
    @property
    def nombre(self) -> str:
        """Obtiene el nombre de la persona"""
        return self._nombre
    
    @nombre.setter
    def nombre(self, valor: str):
        """Establece el nombre de la persona"""
        self._nombre = valor
    
    @property
    def apellido(self) -> str:
        """Obtiene el apellido de la persona"""
        return self._apellido
    
    @apellido.setter
    def apellido(self, valor: str):
        """Establece el apellido de la persona"""
        self._apellido = valor
    
    @property
    def email(self) -> str:
        """Obtiene el email de la persona"""
        return self._email
    
    @email.setter
    def email(self, valor: str):
        """Establece el email de la persona"""
        self._email = valor
    
    @property
    def telefono(self) -> str:
        """Obtiene el teléfono de la persona"""
        return self._telefono
    
    @telefono.setter
    def telefono(self, valor: str):
        """Establece el teléfono de la persona"""
        self._telefono = valor
    
    @property
    def fecha_registro(self) -> datetime:
        """Obtiene la fecha de registro"""
        return self._fecha_registro
    
    @property
    def activo(self) -> bool:
        """Obtiene el estado activo de la persona"""
        return self._activo
    
    @activo.setter
    def activo(self, valor: bool):
        """Establece el estado activo de la persona"""
        self._activo = valor
    
    @property
    def nombre_completo(self) -> str:
        """Retorna el nombre completo de la persona"""
        return f"{self._nombre} {self._apellido}"
    
    @property
    def tiempo_registro(self) -> int:
        """Calcula el tiempo de registro en días"""
        return (datetime.now() - self._fecha_registro).days
    
    # Métodos de negocio
    def validar_email(self) -> bool:
        """
        Valida el formato del email.
        
        Returns:
            bool: True si el email es válido
        """
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, self._email) is not None
    
    def validar_telefono(self) -> bool:
        """
        Valida el formato del teléfono.
        
        Returns:
            bool: True si el teléfono es válido
        """
        import re
        # Patrón para teléfonos chilenos
        pattern = r'^\+?569\d{8}$'
        return re.match(pattern, self._telefono.replace(' ', '')) is not None
    
    def activar(self):
        """Activa la persona en el sistema"""
        self._activo = True
    
    def desactivar(self):
        """Desactiva la persona en el sistema"""
        self._activo = False
    
    def es_activo(self) -> bool:
        """
        Verifica si la persona está activa en el sistema.
        
        Returns:
            bool: True si está activa
        """
        return self._activo
    
    @abstractmethod
    def get_tipo_usuario(self) -> str:
        """Retorna el tipo de usuario"""
        pass
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convierte la persona a diccionario para almacenamiento en Parquet.
        
        Returns:
            Dict[str, Any]: Diccionario con todos los datos de la persona
        """
        return {
            'id_persona': self._id_persona,
            'nombre': self._nombre,
            'apellido': self._apellido,
            'email': self._email,
            'telefono': self._telefono,
            'fecha_registro': self._fecha_registro.strftime('%Y-%m-%d %H:%M:%S'),
            'activo': self._activo,
            'tipo_usuario': self.get_tipo_usuario()
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Persona':
        """
        Crea una persona desde un diccionario.
        
        Args:
            data (Dict[str, Any]): Diccionario con los datos de la persona
            
        Returns:
            Persona: Instancia de la persona correspondiente
            
        Raises:
            ValueError: Si el tipo de usuario no es válido
        """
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
    """
    Clase para representar clientes con atributos específicos.
    
    Attributes:
        _direccion (str): Dirección del cliente
        _balance (float): Balance disponible para compras
        _historial_compras (List): Lista de transacciones de compra
        _preferencias (Dict): Preferencias de compra del cliente
    """
    
    def __init__(self, id_persona: str, nombre: str, apellido: str, 
                 email: str, telefono: str, direccion: str = "", 
                 balance: float = 0.0):
        """
        Inicializa un cliente.
        
        Args:
            id_persona (str): ID que debe comenzar con '1'
            nombre (str): Nombre del cliente
            apellido (str): Apellido del cliente
            email (str): Email del cliente
            telefono (str): Teléfono del cliente
            direccion (str): Dirección del cliente
            balance (float): Balance disponible para compras
        """
        super().__init__(id_persona, nombre, apellido, email, telefono)
        self._direccion = direccion
        self._balance = balance
        self._historial_compras = []
        self._preferencias = {}
    
    # Getters y setters específicos
    @property
    def direccion(self) -> str:
        """Obtiene la dirección del cliente"""
        return self._direccion
    
    @direccion.setter
    def direccion(self, valor: str):
        """Establece la dirección del cliente"""
        self._direccion = valor
    
    @property
    def balance(self) -> float:
        """Obtiene el balance del cliente"""
        return self._balance
    
    @balance.setter
    def balance(self, valor: float):
        """Establece el balance del cliente"""
        self._balance = valor
    
    @property
    def historial_compras(self) -> List:
        """Obtiene el historial de compras"""
        return self._historial_compras.copy()
    
    @property
    def preferencias(self) -> Dict[str, Any]:
        """Obtiene las preferencias del cliente"""
        return self._preferencias.copy()
    
    def get_tipo_usuario(self) -> str:
        """Retorna el tipo de usuario"""
        return "cliente"
    
    def puede_comprar(self, precio: float) -> bool:
        """
        Verifica si el cliente puede realizar una compra.
        
        Args:
            precio (float): Precio del vehículo a comprar
            
        Returns:
            bool: True si puede realizar la compra
        """
        return self._balance >= precio
    
    def agregar_fondos(self, monto: float):
        """
        Agrega fondos al balance del cliente.
        
        Args:
            monto (float): Cantidad a agregar
        """
        if monto > 0:
            self._balance += monto
    
    def descontar_fondos(self, monto: float) -> bool:
        """
        Descuenta fondos del balance del cliente.
        
        Args:
            monto (float): Cantidad a descontar
            
        Returns:
            bool: True si se pudo descontar, False si no hay fondos suficientes
        """
        if self.puede_comprar(monto):
            self._balance -= monto
            return True
        return False
    
    def agregar_compra(self, transaccion):
        """
        Agrega una compra al historial del cliente.
        
        Args:
            transaccion: Objeto transacción a agregar
        """
        self._historial_compras.append(transaccion)
    
    def agregar_preferencia(self, categoria: str, valor: Any):
        """
        Agrega una preferencia de compra.
        
        Args:
            categoria (str): Categoría de preferencia (marca, color, etc.)
            valor (Any): Valor de la preferencia
        """
        self._preferencias[categoria] = valor
    
    def obtener_preferencia(self, categoria: str) -> Any:
        """
        Obtiene una preferencia específica.
        
        Args:
            categoria (str): Categoría de preferencia
            
        Returns:
            Any: Valor de la preferencia o None si no existe
        """
        return self._preferencias.get(categoria)
    
    def calcular_total_compras(self) -> float:
        """
        Calcula el total de compras realizadas.
        
        Returns:
            float: Total de compras en pesos
        """
        return sum(compra.monto for compra in self._historial_compras)
    
    def obtener_vehiculos_comprados(self) -> List[str]:
        """
        Obtiene la lista de IDs de vehículos comprados.
        
        Returns:
            List[str]: Lista de IDs de vehículos
        """
        return [compra.id_vehiculo for compra in self._historial_compras]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el cliente a diccionario"""
        data = super().to_dict()
        data['direccion'] = self._direccion
        data['balance'] = self._balance
        # Convertir preferencias a string para evitar problemas con Parquet
        data['preferencias'] = str(self._preferencias) if self._preferencias else '{}'
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Cliente':
        """Crea un cliente desde un diccionario"""
        return cls(
            id_persona=data['id_persona'],
            nombre=data['nombre'],
            apellido=data['apellido'],
            email=data['email'],
            telefono=data['telefono'],
            direccion=data.get('direccion', ''),
            balance=float(data.get('balance', 0.0))
        )


class Empleado(Persona):
    """
    Clase para representar empleados con atributos específicos.
    
    Attributes:
        _cargo (str): Cargo del empleado
        _salario (float): Salario base del empleado
        _fecha_contratacion (datetime): Fecha de contratación
        _historial_ventas (List): Lista de transacciones de venta
        _comision_total (float): Comisión total acumulada
        _metas_ventas (Dict): Metas de ventas del empleado
    """
    
    def __init__(self, id_persona: str, nombre: str, apellido: str, 
                 email: str, telefono: str, cargo: str = "Vendedor",
                 salario: float = 0.0):
        """
        Inicializa un empleado.
        
        Args:
            id_persona (str): ID que debe comenzar con '2'
            nombre (str): Nombre del empleado
            apellido (str): Apellido del empleado
            email (str): Email del empleado
            telefono (str): Teléfono del empleado
            cargo (str): Cargo del empleado
            salario (float): Salario base del empleado
        """
        super().__init__(id_persona, nombre, apellido, email, telefono)
        self._cargo = cargo
        self._salario = salario
        self._fecha_contratacion = datetime.now()
        self._historial_ventas = []
        self._comision_total = 0.0
        self._metas_ventas = {}
    
    # Getters y setters específicos
    @property
    def cargo(self) -> str:
        """Obtiene el cargo del empleado"""
        return self._cargo
    
    @cargo.setter
    def cargo(self, valor: str):
        """Establece el cargo del empleado"""
        self._cargo = valor
    
    @property
    def salario(self) -> float:
        """Obtiene el salario del empleado"""
        return self._salario
    
    @salario.setter
    def salario(self, valor: float):
        """Establece el salario del empleado"""
        self._salario = valor
    
    @property
    def fecha_contratacion(self) -> datetime:
        """Obtiene la fecha de contratación"""
        return self._fecha_contratacion
    
    @property
    def historial_ventas(self) -> List:
        """Obtiene el historial de ventas"""
        return self._historial_ventas.copy()
    
    @property
    def comision_total(self) -> float:
        """Obtiene la comisión total acumulada"""
        return self._comision_total
    
    @property
    def metas_ventas(self) -> Dict[str, Any]:
        """Obtiene las metas de ventas"""
        return self._metas_ventas.copy()
    
    def get_tipo_usuario(self) -> str:
        """Retorna el tipo de usuario"""
        return "empleado"
    
    def calcular_comision(self, precio_venta: float) -> float:
        """
        Calcula la comisión por una venta.
        
        Args:
            precio_venta (float): Precio de la venta
            
        Returns:
            float: Comisión calculada (5% del precio)
        """
        return precio_venta * 0.05
    
    def agregar_venta(self, transaccion):
        """
        Agrega una venta al historial del empleado.
        
        Args:
            transaccion: Objeto transacción a agregar
        """
        self._historial_ventas.append(transaccion)
        self._comision_total += transaccion.comision
    
    def establecer_meta_ventas(self, periodo: str, meta: float):
        """
        Establece una meta de ventas para un período.
        
        Args:
            periodo (str): Período de la meta (mensual, trimestral, etc.)
            meta (float): Meta de ventas en pesos
        """
        self._metas_ventas[periodo] = meta
    
    def obtener_meta_ventas(self, periodo: str) -> Optional[float]:
        """
        Obtiene la meta de ventas para un período.
        
        Args:
            periodo (str): Período de la meta
            
        Returns:
            Optional[float]: Meta de ventas o None si no existe
        """
        return self._metas_ventas.get(periodo)
    
    def calcular_ventas_periodo(self, fecha_inicio: datetime, 
                               fecha_fin: datetime) -> float:
        """
        Calcula las ventas en un período específico.
        
        Args:
            fecha_inicio (datetime): Fecha de inicio del período
            fecha_fin (datetime): Fecha de fin del período
            
        Returns:
            float: Total de ventas en el período
        """
        ventas_periodo = [
            venta for venta in self._historial_ventas
            if fecha_inicio <= venta.fecha <= fecha_fin
        ]
        return sum(venta.monto for venta in ventas_periodo)
    
    def calcular_comision_periodo(self, fecha_inicio: datetime, 
                                fecha_fin: datetime) -> float:
        """
        Calcula la comisión en un período específico.
        
        Args:
            fecha_inicio (datetime): Fecha de inicio del período
            fecha_fin (datetime): Fecha de fin del período
            
        Returns:
            float: Total de comisiones en el período
        """
        ventas_periodo = [
            venta for venta in self._historial_ventas
            if fecha_inicio <= venta.fecha <= fecha_fin
        ]
        return sum(venta.comision for venta in ventas_periodo)
    
    def obtener_rendimiento(self) -> float:
        """
        Calcula el rendimiento del empleado basado en ventas.
        
        Returns:
            float: Porcentaje de rendimiento (0-100)
        """
        if not self._historial_ventas:
            return 0.0
        
        # Rendimiento basado en número de ventas y monto total
        num_ventas = len(self._historial_ventas)
        total_ventas = sum(venta.monto for venta in self._historial_ventas)
        
        # Factor de rendimiento (ventas por mes promedio)
        meses_trabajando = max(1, (datetime.now() - self._fecha_contratacion).days / 30)
        ventas_por_mes = num_ventas / meses_trabajando
        
        return min(100.0, ventas_por_mes * 10)  # Máximo 100%
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el empleado a diccionario"""
        data = super().to_dict()
        data['cargo'] = self._cargo
        data['salario'] = self._salario
        data['fecha_contratacion'] = self._fecha_contratacion.strftime('%Y-%m-%d %H:%M:%S')
        data['comision_total'] = self._comision_total
        data['metas_ventas'] = self._metas_ventas
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Empleado':
        """Crea un empleado desde un diccionario"""
        return cls(
            id_persona=data['id_persona'],
            nombre=data['nombre'],
            apellido=data['apellido'],
            email=data['email'],
            telefono=data['telefono'],
            cargo=data.get('cargo', 'Vendedor'),
            salario=float(data.get('salario', 0.0))
        )


class Administrador(Persona):
    """
    Clase para representar administradores con atributos específicos.
    
    Attributes:
        _nivel_acceso (str): Nivel de acceso del administrador
        _permisos (List[str]): Lista de permisos específicos
        _fecha_nombramiento (datetime): Fecha de nombramiento como administrador
        _reportes_generados (List): Historial de reportes generados
    """
    
    def __init__(self, id_persona: str, nombre: str, apellido: str, 
                 email: str, telefono: str, nivel_acceso: str = "completo"):
        """
        Inicializa un administrador.
        
        Args:
            id_persona (str): ID que debe comenzar con '3'
            nombre (str): Nombre del administrador
            apellido (str): Apellido del administrador
            email (str): Email del administrador
            telefono (str): Teléfono del administrador
            nivel_acceso (str): Nivel de acceso del administrador
        """
        super().__init__(id_persona, nombre, apellido, email, telefono)
        self._nivel_acceso = nivel_acceso
        self._permisos = self._obtener_permisos_por_nivel(nivel_acceso)
        self._fecha_nombramiento = datetime.now()
        self._reportes_generados = []
    
    # Getters y setters específicos
    @property
    def nivel_acceso(self) -> str:
        """Obtiene el nivel de acceso"""
        return self._nivel_acceso
    
    @nivel_acceso.setter
    def nivel_acceso(self, valor: str):
        """Establece el nivel de acceso"""
        self._nivel_acceso = valor
        self._permisos = self._obtener_permisos_por_nivel(valor)
    
    @property
    def permisos(self) -> List[str]:
        """Obtiene la lista de permisos"""
        return self._permisos.copy()
    
    @property
    def fecha_nombramiento(self) -> datetime:
        """Obtiene la fecha de nombramiento"""
        return self._fecha_nombramiento
    
    @property
    def reportes_generados(self) -> List:
        """Obtiene el historial de reportes"""
        return self._reportes_generados.copy()
    
    def get_tipo_usuario(self) -> str:
        """Retorna el tipo de usuario"""
        return "administrador"
    
    def _obtener_permisos_por_nivel(self, nivel: str) -> List[str]:
        """
        Obtiene los permisos según el nivel de acceso.
        
        Args:
            nivel (str): Nivel de acceso
            
        Returns:
            List[str]: Lista de permisos
        """
        permisos_base = ['dashboard', 'reportes_basicos']
        
        if nivel == "completo":
            return permisos_base + [
                'crud_vehiculos', 'crud_usuarios', 'crud_transacciones',
                'reportes_avanzados', 'configuracion_sistema', 'backup_restore'
            ]
        elif nivel == "intermedio":
            return permisos_base + [
                'crud_vehiculos', 'reportes_avanzados'
            ]
        else:  # básico
            return permisos_base
    
    def tiene_permiso(self, accion: str) -> bool:
        """
        Verifica si el administrador tiene un permiso específico.
        
        Args:
            accion (str): Acción a verificar
            
        Returns:
            bool: True si tiene el permiso
        """
        return accion in self._permisos
    
    def agregar_permiso(self, permiso: str):
        """
        Agrega un permiso al administrador.
        
        Args:
            permiso (str): Permiso a agregar
        """
        if permiso not in self._permisos:
            self._permisos.append(permiso)
    
    def remover_permiso(self, permiso: str):
        """
        Remueve un permiso del administrador.
        
        Args:
            permiso (str): Permiso a remover
        """
        if permiso in self._permisos:
            self._permisos.remove(permiso)
    
    def generar_reporte(self, tipo_reporte: str, parametros: Dict[str, Any]) -> Dict[str, Any]:
        """
        Genera un reporte del tipo especificado.
        
        Args:
            tipo_reporte (str): Tipo de reporte a generar
            parametros (Dict[str, Any]): Parámetros del reporte
            
        Returns:
            Dict[str, Any]: Reporte generado
            
        Raises:
            ValueError: Si no tiene permisos para generar el reporte
        """
        if not self.tiene_permiso('reportes_basicos'):
            raise ValueError("No tiene permisos para generar reportes")
        
        reporte = {
            'tipo': tipo_reporte,
            'fecha_generacion': datetime.now(),
            'parametros': parametros,
            'generado_por': self._id_persona
        }
        
        self._reportes_generados.append(reporte)
        return reporte
    
    def obtener_estadisticas_sistema(self) -> Dict[str, Any]:
        """
        Obtiene estadísticas generales del sistema.
        
        Returns:
            Dict[str, Any]: Estadísticas del sistema
        """
        if not self.tiene_permiso('dashboard'):
            raise ValueError("No tiene permisos para ver estadísticas")
        
        # Este método sería implementado en la clase Concesionaria
        return {
            'total_usuarios': 0,
            'total_vehiculos': 0,
            'total_transacciones': 0,
            'ventas_mes': 0.0
        }
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el administrador a diccionario"""
        data = super().to_dict()
        data['nivel_acceso'] = self._nivel_acceso
        data['permisos'] = self._permisos
        data['fecha_nombramiento'] = self._fecha_nombramiento.strftime('%Y-%m-%d %H:%M:%S')
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Administrador':
        """Crea un administrador desde un diccionario"""
        return cls(
            id_persona=data['id_persona'],
            nombre=data['nombre'],
            apellido=data['apellido'],
            email=data['email'],
            telefono=data['telefono'],
            nivel_acceso=data.get('nivel_acceso', 'completo')
        ) 