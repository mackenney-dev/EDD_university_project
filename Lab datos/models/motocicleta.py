from .vehiculo import Vehiculo

class Motocicleta(Vehiculo):
    def __init__(self, id_vehiculo, marca, modelo, anio, color, precio, cilindrada, tipo_manubrio):
        super().__init__(id_vehiculo, marca, modelo, anio, color, precio)
        self.__cilindrada = cilindrada
        self.__tipo_manubrio = tipo_manubrio

    def hacer_wheelie(self):
        print("Realizando un wheelie.")

    def get_cilindrada(self):
        return self.__cilindrada

    def get_tipo_manubrio(self):
        return self.__tipo_manubrio

    def __str__(self):
        return f"Motocicleta: {super().__str__()} - Cilindrada: {self.__cilindrada}cc"
