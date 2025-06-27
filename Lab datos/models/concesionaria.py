from datetime import date
from .inventario import Inventario
from .venta import Venta
from .cliente import Cliente
from .empleado import Empleado

class Concesionaria:
    def __init__(self, id_concesionaria, nombre, direccion):
        self.__id_concesionaria = id_concesionaria
        self.__nombre = nombre
        self.__direccion = direccion
        self.__lista_clientes = []
        self.__lista_empleados = []
        self.__ventas_registradas = []
        self.__inventario = Inventario()

    def agregar_vehiculo_local(self, vehiculo):
        # Método para mantener una copia en memoria (no usado para persistencia)
        self.__inventario.agregar_vehiculo(vehiculo)

    def agregar_persona(self, persona):
        from .cliente import Cliente
        from .empleado import Empleado
        if isinstance(persona, Cliente):
            self.__lista_clientes.append(persona)
            print(f"Cliente agregado: {persona.get_nombre_completo()}")
        elif isinstance(persona, Empleado):
            self.__lista_empleados.append(persona)
            print(f"Empleado agregado: {persona.get_nombre_completo()}")
        else:
            print("Tipo de persona no reconocido.")

    def generar_reporte_ventas(self):
        reporte = "Reporte de Ventas:\n"
        for venta in self.__ventas_registradas:
            reporte += venta.generar_factura() + "\n\n"
        return reporte

    def __str__(self):
        return f"Concesionaria: {self.__nombre} - Dirección: {self.__direccion}"
