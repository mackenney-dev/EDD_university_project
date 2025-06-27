from .vehiculo import Vehiculo

class Camion(Vehiculo):
    def __init__(self, id_vehiculo, marca, modelo, anio, color, precio, capacidad_carga, num_ejes):
        super().__init__(id_vehiculo, marca, modelo, anio, color, precio)
        self.__capacidad_carga = capacidad_carga
        self.__num_ejes = num_ejes

    def cargar(self, carga):
        print(f"Cargando {carga} kg de carga.")

    def descargar(self, carga):
        print(f"Descargando {carga} kg de carga.")

    def get_capacidad_carga(self):
        return self.__capacidad_carga

    def get_num_ejes(self):
        return self.__num_ejes

    def __str__(self):
        return f"Camión: {super().__str__()} - Capacidad: {self.__capacidad_carga} kg - Ejes: {self.__num_ejes}"
