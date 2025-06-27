class Persona:
    def __init__(self, id_persona, nombre, apellido, dni, telefono):
        self.__id = id_persona
        self.__nombre = nombre
        self.__apellido = apellido
        self.__dni = dni
        self.__telefono = telefono

    def registrarse(self):
        print(f"{self.__nombre} {self.__apellido} se ha registrado con DNI {self.__dni}.")

    def actualizar_perfil(self, nombre=None, apellido=None, telefono=None):
        if nombre:
            self.__nombre = nombre
        if apellido:
            self.__apellido = apellido
        if telefono:
            self.__telefono = telefono
        print(f"Perfil actualizado: {self.get_nombre_completo()} - Tel: {self.__telefono}")

    def get_nombre_completo(self):
        return f"{self.__nombre} {self.__apellido}"

    def __str__(self):
        return f"Persona({self.__id}, {self.get_nombre_completo()})"
