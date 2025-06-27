class Vehiculo:
    def __init__(self, id_vehiculo, marca, modelo, anio, color, precio):
        self.__id = id_vehiculo
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__color = color
        self.__precio = precio
        self.__disponible = True

    def encender(self):
        print(f"El {self.__marca} {self.__modelo} está encendido.")

    def apagar(self):
        print(f"El {self.__marca} {self.__modelo} se ha apagado.")

    def acelerar(self):
        print(f"El {self.__marca} {self.__modelo} está acelerando.")

    def calcular_precio_final(self):
        return self.__precio

    def vender(self):
        self.__disponible = False

    def esta_disponible(self):
        return self.__disponible

    def get_precio(self):
        return self.__precio

    def get_id(self):
        return self.__id

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_anio(self):
        return self.__anio

    def get_color(self):
        return self.__color

    def __str__(self):
        return f"{self.__marca} {self.__modelo} ({self.__anio}) - Color: {self.__color}"
