from .persona import Persona

class Cliente(Persona):
    def __init__(self, id_persona, nombre, apellido, dni, telefono, credito_disponible):
        super().__init__(id_persona, nombre, apellido, dni, telefono)
        self.__credito_disponible = credito_disponible
        self.__historial_ventas = []

    def comprar(self, id_vehiculo, db_manager):
        # Recupera el vehículo desde la DB por su id
        vehiculo_db = db_manager.get_vehicle_by_id(id_vehiculo)
        if vehiculo_db is None:
            print("El vehículo no existe en la base de datos.")
            return

        disponible = vehiculo_db[-1]  # último campo: disponible (1 o 0)
        precio = vehiculo_db[6]  # Columna precio
        if disponible != 1:
            print("El vehículo no está disponible para la venta.")
            return

        if precio > self.__credito_disponible:
            print("Crédito insuficiente para realizar la compra.")
            return

        # Simulamos la venta: se reduce el crédito y se marca el vehículo como vendido
        db_manager.remove_vehicle(id_vehiculo)
        self.__credito_disponible -= precio
        print(f"{self.get_nombre_completo()} compró el vehículo con ID {id_vehiculo} por ${precio}.")
        # En un sistema real se registraría la venta en la tabla de ventas
        # Aquí solo actualizamos la disponibilidad en la base de datos

    def solicitar_prueba(self, id_vehiculo, db_manager):
        vehiculo_db = db_manager.get_vehicle_by_id(id_vehiculo)
        if vehiculo_db:
            print(f"{self.get_nombre_completo()} solicita una prueba de manejo del vehículo {vehiculo_db[2]} {vehiculo_db[3]} ({vehiculo_db[4]}).")
        else:
            print("El vehículo no existe.")

    def __str__(self):
        return f"Cliente: {self.get_nombre_completo()} - Crédito: ${self.__credito_disponible}"
