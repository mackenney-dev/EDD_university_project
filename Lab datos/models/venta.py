from datetime import date

class Venta:
    def __init__(self, id_venta, vehiculo, cliente, empleado, fecha, precio_venta):
        self.__id_venta = id_venta
        self.__vehiculo = vehiculo
        self.__cliente = cliente
        self.__empleado = empleado
        self.__fecha = fecha
        self.__precio_venta = precio_venta

    def generar_factura(self):
        factura = f"""\
Factura de Venta:
-------------------------
Venta ID: {self.__id_venta}
Fecha: {self.__fecha}
Vehículo: {self.__vehiculo}
Cliente: {self.__cliente.get_nombre_completo()}
Vendedor: {self.__empleado.get_nombre_completo()}
Precio: ${self.__precio_venta}
-------------------------"""
        return factura

    def __str__(self):
        return f"Venta {self.__id_venta}: {self.__vehiculo} a {self.__cliente.get_nombre_completo()}"
