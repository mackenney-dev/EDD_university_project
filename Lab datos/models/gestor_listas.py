import pandas as pd
import os
from models.cliente import Cliente
from models.empleado import Empleado
from models.automovil import Automovil
from models.motocicleta import Motocicleta
from models.camion import Camion

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None

    def insertar(self, dato):
        nuevo = Nodo(dato)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    def to_dataframe(self):
        data = []
        actual = self.cabeza
        while actual:
            obj = actual.dato
            # Cliente
            if isinstance(obj, Cliente):
                data.append({
                    "ID": obj._Persona__id,
                    "Nombre": obj._Persona__nombre,
                    "Apellido": obj._Persona__apellido,
                    "DNI": obj._Persona__dni,
                    "Teléfono": obj._Persona__telefono,
                    "Crédito": obj._Cliente__credito_disponible
                })
            # Empleado
            elif isinstance(obj, Empleado):
                data.append({
                    "ID": obj._Persona__id,
                    "Nombre": obj._Persona__nombre,
                    "Apellido": obj._Persona__apellido,
                    "DNI": obj._Persona__dni,
                    "Teléfono": obj._Persona__telefono,
                    "ID Empleado": obj._Empleado__id_empleado,
                    "Puesto": obj._Empleado__puesto,
                    "Salario": obj._Empleado__salario
                })
            # Automóvil
            elif isinstance(obj, Automovil):
                data.append({
                    "ID": obj.get_id(),
                    "Marca": obj.get_marca(),
                    "Modelo": obj.get_modelo(),
                    "Año": obj.get_anio(),
                    "Color": obj.get_color(),
                    "Precio": obj.get_precio(),
                    "Puertas": obj.get_num_puertas(),
                    "Combustible": obj.get_tipo_combustible()
                })
            # Motocicleta
            elif isinstance(obj, Motocicleta):
                data.append({
                    "ID": obj.get_id(),
                    "Marca": obj.get_marca(),
                    "Modelo": obj.get_modelo(),
                    "Año": obj.get_anio(),
                    "Color": obj.get_color(),
                    "Precio": obj.get_precio(),
                    "Cilindrada": obj.get_cilindrada(),
                    "Manubrio": obj.get_tipo_manubrio()
                })
            # Camión
            elif isinstance(obj, Camion):
                data.append({
                    "ID": obj.get_id(),
                    "Marca": obj.get_marca(),
                    "Modelo": obj.get_modelo(),
                    "Año": obj.get_anio(),
                    "Color": obj.get_color(),
                    "Precio": obj.get_precio(),
                    "Carga (kg)": obj.get_capacidad_carga(),
                    "Ejes": obj.get_num_ejes()
                })
            actual = actual.siguiente
        return pd.DataFrame(data)

    def guardar_csv(self, ruta):
        df = self.to_dataframe()
        df.to_csv(ruta, index=False)

    def cargar_desde_csv(self, ruta, clase):
        if not os.path.exists(ruta):
            return
        df = pd.read_csv(ruta)
        for _, fila in df.iterrows():
            if clase == "cliente":
                obj = Cliente(int(fila["ID"]), fila["Nombre"], fila["Apellido"],
                              str(fila["DNI"]), str(fila["Teléfono"]),
                              float(fila["Crédito"]))
            elif clase == "empleado":
                obj = Empleado(int(fila["ID"]), fila["Nombre"], fila["Apellido"],
                               str(fila["DNI"]), str(fila["Teléfono"]),
                               str(fila["ID Empleado"]), fila["Puesto"],
                               float(fila["Salario"]))
            elif clase == "automovil":
                obj = Automovil(int(fila["ID"]), fila["Marca"], fila["Modelo"],
                                int(fila["Año"]), fila["Color"],
                                float(fila["Precio"]),
                                int(fila["Puertas"]), fila["Combustible"])
            elif clase == "motocicleta":
                obj = Motocicleta(int(fila["ID"]), fila["Marca"], fila["Modelo"],
                                  int(fila["Año"]), fila["Color"],
                                  float(fila["Precio"]),
                                  int(fila["Cilindrada"]), fila["Manubrio"])
            elif clase == "camion":
                obj = Camion(int(fila["ID"]), fila["Marca"], fila["Modelo"],
                             int(fila["Año"]), fila["Color"],
                             float(fila["Precio"]),
                             float(fila["Carga (kg)"]), int(fila["Ejes"]))
            self.insertar(obj)

    def filtrar_multiple(self):
        df = self.to_dataframe()
        if df.empty:
            print("No hay datos para filtrar.")
            return df

        cols = list(df.columns)
        print("Columnas disponibles:")
        for i, c in enumerate(cols, 1):
            print(f"{i}. {c}")

        try:
            n = int(input("¿Cuántos filtros encadenar? "))
        except:
            print("Entrada no válida.")
            return df

        df_f = df.copy()
        for idx in range(n):
            try:
                sel = int(input(f"Filtro #{idx+1}, columna (número): ")) - 1
                col = cols[sel]
                op = input("Operador (==, !=, >, <, >=, <=, contains): ")
                val = input("Valor: ")
                if op == "==":
                    df_f = df_f[df_f[col] == val]
                elif op == "!=":
                    df_f = df_f[df_f[col] != val]
                elif op in (">", "<", ">=", "<="):
                    df_f = df_f.query(f"`{col}` {op} {float(val)}")
                elif op == "contains":
                    df_f = df_f[df_f[col].astype(str).str.contains(val, case=False)]
                else:
                    print("Operador inválido, se omite.")
            except Exception as e:
                print("Error al filtrar:", e)
        return df_f
