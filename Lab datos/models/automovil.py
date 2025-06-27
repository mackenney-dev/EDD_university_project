from .vehiculo import Vehiculo

class Automovil(Vehiculo):
    def __init__(self, id_vehiculo, marca, modelo, anio, color, precio, num_puertas, tipo_combustible):
        super().__init__(id_vehiculo, marca, modelo, anio, color, precio)
        self.__num_puertas = num_puertas
        self.__tipo_combustible = tipo_combustible

    def abrir_maletero(self):
        print("Maletero abierto.")

    def get_num_puertas(self):
        return self.__num_puertas

    def get_tipo_combustible(self):
        return self.__tipo_combustible

    def __str__(self):
        return f"Automóvil: {super().__str__()} - Puertas: {self.__num_puertas} - Combustible: {self.__tipo_combustible}"
