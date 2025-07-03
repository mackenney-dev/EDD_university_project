"""
Sistema de autenticación para usuarios
"""
import os
import hashlib
import pandas as pd
from tkinter import messagebox
from src.config import CSV_FILES


class AuthManager:
    """Clase para manejar autenticación de usuarios"""
    
    def __init__(self):
        self.csv_files = CSV_FILES
        self.init_auth_files()
    
    def init_auth_files(self):
        """Inicializar archivos CSV de autenticación con datos de ejemplo"""
        
        # Archivo de clientes con autenticación
        if not os.path.exists(self.csv_files['clientes_auth']):
            clientes_auth_data = {
                'ID': [1001, 1002, 1003],
                'Nombre': ['Juan', 'María', 'Carlos'],
                'Apellido': ['Pérez', 'González', 'Rodríguez'],
                'Clave': [self.hash_password('1234'), self.hash_password('5678'), self.hash_password('9012')],
                'Balance': [50000.00, 75000.00, 45000.00]
            }
            pd.DataFrame(clientes_auth_data).to_csv(self.csv_files['clientes_auth'], index=False)

        # Archivo de empleados con autenticación
        if not os.path.exists(self.csv_files['empleados_auth']):
            empleados_auth_data = {
                'ID': [2001, 2002, 2003],
                'Nombre': ['Pedro', 'Andrea', 'Miguel'],
                'Apellido': ['Silva', 'Herrera', 'Castro'],
                'Clave': [self.hash_password('emp1'), self.hash_password('emp2'), self.hash_password('emp3')],
                'Puesto': ['Vendedor Senior', 'Vendedora', 'Gerente de Ventas'],
                'Salario': [850000, 750000, 1200000]
            }
            pd.DataFrame(empleados_auth_data).to_csv(self.csv_files['empleados_auth'], index=False)

        # Archivo de administradores con autenticación
        if not os.path.exists(self.csv_files['administradores_auth']):
            admin_auth_data = {
                'ID': [3001, 3002],
                'Nombre': ['Admin', 'Supervisor'],
                'Apellido': ['Principal', 'General'],
                'Clave': [self.hash_password('admin123'), self.hash_password('super456')]
            }
            pd.DataFrame(admin_auth_data).to_csv(self.csv_files['administradores_auth'], index=False)

    def hash_password(self, password: str) -> str:
        """Crear hash de la contraseña"""
        return hashlib.sha256(password.encode()).hexdigest()

    def validate_cliente(self, client_id, name, password):
        """Validar credenciales de cliente"""
        try:
            df_clientes = pd.read_csv(self.csv_files['clientes_auth'])
            cliente_row = df_clientes[
                (df_clientes['ID'] == client_id) & 
                (df_clientes['Nombre'].str.lower() == name.lower())
            ]
            
            if cliente_row.empty:
                return None, "ID o nombre incorrectos."
            
            # Verificar contraseña
            stored_password_hash = cliente_row.iloc[0]['Clave']
            if self.hash_password(password) != stored_password_hash:
                return None, "Contraseña incorrecta."
            
            # Login exitoso
            user_data = {
                'id': int(cliente_row.iloc[0]['ID']),
                'nombre': cliente_row.iloc[0]['Nombre'],
                'apellido': cliente_row.iloc[0]['Apellido'],
                'balance': float(cliente_row.iloc[0]['Balance']),
                'tipo': 'cliente'
            }
            return user_data, "Login exitoso"
            
        except FileNotFoundError:
            return None, "Sistema de usuarios no inicializado."
        except Exception as e:
            return None, f"Error al validar credenciales: {e}"

    def validate_empleado(self, emp_id, name, password):
        """Validar credenciales de empleado"""
        try:
            df_empleados = pd.read_csv(self.csv_files['empleados_auth'])
            empleado_row = df_empleados[
                (df_empleados['ID'] == emp_id) & 
                (df_empleados['Nombre'].str.lower() == name.lower())
            ]
            
            if empleado_row.empty:
                return None, "ID o nombre incorrectos."
            
            # Verificar contraseña
            stored_password_hash = empleado_row.iloc[0]['Clave']
            if self.hash_password(password) != stored_password_hash:
                return None, "Contraseña incorrecta."
            
            # Login exitoso
            user_data = {
                'id': int(empleado_row.iloc[0]['ID']),
                'nombre': empleado_row.iloc[0]['Nombre'],
                'apellido': empleado_row.iloc[0]['Apellido'],
                'puesto': empleado_row.iloc[0]['Puesto'],
                'salario': float(empleado_row.iloc[0]['Salario']),
                'tipo': 'empleado'
            }
            return user_data, "Login exitoso"
            
        except FileNotFoundError:
            return None, "Sistema de usuarios no inicializado."
        except Exception as e:
            return None, f"Error al validar credenciales: {e}"

    def validate_admin(self, admin_id, name, password):
        """Validar credenciales de administrador"""
        try:
            df_admin = pd.read_csv(self.csv_files['administradores_auth'])
            admin_row = df_admin[
                (df_admin['ID'] == admin_id) & 
                (df_admin['Nombre'].str.lower() == name.lower())
            ]
            
            if admin_row.empty:
                return None, "ID o nombre incorrectos."
            
            # Verificar contraseña
            stored_password_hash = admin_row.iloc[0]['Clave']
            if self.hash_password(password) != stored_password_hash:
                return None, "Contraseña incorrecta."
            
            # Login exitoso
            user_data = {
                'id': int(admin_row.iloc[0]['ID']),
                'nombre': admin_row.iloc[0]['Nombre'],
                'apellido': admin_row.iloc[0]['Apellido'],
                'tipo': 'administrador'
            }
            return user_data, "Login exitoso"
            
        except FileNotFoundError:
            return None, "Sistema de usuarios no inicializado."
        except Exception as e:
            return None, f"Error al validar credenciales: {e}"

    def register_cliente(self, cliente_id, nombre, apellido, password):
        """Registrar un nuevo cliente"""
        try:
            # Crear diccionario con los datos del nuevo cliente
            new_cliente = {
                'ID': [int(cliente_id)],
                'Nombre': [nombre],
                'Apellido': [apellido],
                'Clave': [self.hash_password(password)],
                'Balance': [0.0]  # Balance inicial
            }
            
            # Cargar clientes existentes
            df_clientes = pd.read_csv(self.csv_files['clientes_auth'])
            
            # Verificar si el ID ya existe
            if int(cliente_id) in df_clientes['ID'].values:
                return False, "Ya existe un cliente con ese ID."
            
            # Crear DataFrame del nuevo cliente
            df_new = pd.DataFrame(new_cliente)
            
            # Concatenar con clientes existentes
            df_clientes = pd.concat([df_clientes, df_new], ignore_index=True)
            
            # Guardar en CSV
            df_clientes.to_csv(self.csv_files['clientes_auth'], index=False)
            
            return True, "Cliente registrado exitosamente."
            
        except ValueError:
            return False, "El ID debe ser un número entero."
        except Exception as e:
            return False, f"Error al registrar cliente: {str(e)}"

    def update_client_balance(self, cliente_id, new_balance):
        """Actualizar balance de un cliente"""
        try:
            df_clientes = pd.read_csv(self.csv_files['clientes_auth'])
            cliente_index = df_clientes[df_clientes['ID'] == cliente_id].index
            if not cliente_index.empty:
                df_clientes.loc[cliente_index[0], 'Balance'] = new_balance
                df_clientes.to_csv(self.csv_files['clientes_auth'], index=False)
                return True
            return False
        except Exception as e:
            print(f"Error actualizando balance: {e}")
            return False

    def get_all_clients(self):
        """Obtener todos los clientes"""
        try:
            return pd.read_csv(self.csv_files['clientes_auth'])
        except FileNotFoundError:
            return pd.DataFrame()
