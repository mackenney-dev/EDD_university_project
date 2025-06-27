from .persona import Persona

class Empleado(Persona):
    def __init__(self, id_persona, nombre, apellido, dni, telefono, id_empleado, puesto, salario):
        super().__init__(id_persona, nombre, apellido, dni, telefono)
        self.__id_empleado = id_empleado
        self.__puesto = puesto
        self.__salario = salario

    def vender(self, id_vehiculo, cliente, db_manager):
        print(f"Empleado {self.get_nombre_completo()} procesa la venta del vehículo ID {id_vehiculo} para {cliente.get_nombre_completo()}.")
        cliente.comprar(id_vehiculo, db_manager)

    def atender_cliente(self):
        print(f"Empleado {self.get_nombre_completo()} está atendiendo a un cliente.")

    def __str__(self):
        return f"Empleado: {self.get_nombre_completo()} - Puesto: {self.__puesto}"
