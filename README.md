# ChileAutos - Sistema de Concesionaria de Vehículos

## Descripción

ChileAutos es un sistema de gestión completo para concesionarias de vehículos desarrollado en Python con Tkinter. El sistema implementa programación orientada a objetos (POO) con herencia, modularidad extrema y una interfaz gráfica profesional.

## Características Principales

### 🏗️ Arquitectura y Diseño
- **Programación Orientada a Objetos (POO)**: Implementación completa con herencia, polimorfismo y encapsulamiento
- **Modularidad Extrema**: Separación clara de responsabilidades en módulos y paquetes
- **Patrón MVC**: Separación de lógica de negocio, datos e interfaz de usuario
- **Persistencia de Datos**: Almacenamiento en archivos CSV

### 👥 Tipos de Usuarios
1. **Cliente** (ID: 1xxx)
   - Explorar catálogo de vehículos
   - Filtrar y buscar vehículos
   - Comprar vehículos
   - Ver historial de compras

2. **Empleado** (ID: 2xxx)
   - Acceso al catálogo para ventas
   - Ver historial de ventas propias
   - Consultar información de clientes
   - Gestionar comisiones

3. **Administrador** (ID: 3xxx)
   - Dashboard completo con 4 paneles
   - KPIs y métricas financieras
   - Gráficos y visualizaciones
   - Consultas avanzadas (Query by Example)

### 🚗 Tipos de Vehículos
- **Automóviles**: Marca, modelo, año, color, precio, puertas, combustible
- **Motocicletas**: Marca, modelo, año, color, precio, cilindrada
- **Camiones**: Marca, modelo, año, color, precio, capacidad de carga, ejes

### 📊 Dashboard Administrativo
1. **Resumen General**: Métricas principales y transacciones recientes
2. **KPIs y Estadísticas**: Indicadores clave de rendimiento
3. **Gráficos**: Visualizaciones de ventas y distribución de vehículos
4. **Query by Example**: Filtros avanzados y consultas personalizadas

## Estructura del Proyecto

```
chileautos/
├── main_compact.py              # Archivo principal (orquestador)
├── models/                      # Modelos de dominio
│   ├── __init__.py
│   ├── persona.py              # Clases Persona, Cliente, Empleado, Administrador
│   ├── vehiculo.py             # Clases Vehiculo, Automovil, Motocicleta, Camion
│   ├── transaccion.py          # Clase Transaccion
│   └── concesionaria.py        # Clase principal Concesionaria
├── src/                        # Código fuente principal
│   ├── __init__.py
│   ├── data/                   # Gestión de datos
│   │   ├── __init__.py
│   │   └── data_manager.py     # Gestor de archivos CSV
│   └── ui/                     # Interfaces de usuario
│       ├── __init__.py
│       ├── login_window.py     # Ventana de login unificada
│       ├── main_window.py      # Ventana principal
│       ├── catalog_window.py   # Catálogo de vehículos
│       ├── client_window.py    # Interfaz de cliente
│       ├── employee_window.py  # Interfaz de empleado
│       └── admin_window.py     # Dashboard de administrador
├── utils/                      # Utilidades
│   ├── __init__.py
│   └── config.py               # Configuración global
├── data/                       # Archivos de datos (generados automáticamente)
│   ├── users.csv
│   ├── vehicles.csv
│   └── transactions.csv
├── assets/                     # Recursos (imágenes, etc.)
│   └── images/
│       └── vehicles/
└── README.md                   # Este archivo
```

## Instalación y Ejecución

### Requisitos Previos
- Python 3.8 o superior
- Tkinter (incluido con Python)
- matplotlib (para gráficos)

### Instalación de Dependencias
```bash
pip install matplotlib
```

### Ejecución del Sistema
```bash
python main_compact.py
```

## Datos de Ejemplo

El sistema incluye datos de ejemplo que se crean automáticamente en la primera ejecución:

### Usuarios de Prueba
- **Clientes**: 1001 (Juan Pérez), 1002 (María González), 1003 (Carlos Rodríguez)
- **Empleados**: 2001 (Ana Martínez), 2002 (Luis Fernández), 2003 (Patricia Silva)
- **Administradores**: 3001 (Roberto Mendoza)

### Vehículos de Ejemplo
- **Automóviles**: Toyota Corolla, Honda Civic, Nissan Sentra
- **Motocicletas**: Yamaha YZF-R3, Honda CBR 600RR
- **Camiones**: Volvo FH16, Scania R500

## Arquitectura del Sistema

### Modelo de Dominio

#### Jerarquía de Personas
```
Persona (abstracta)
├── Cliente
├── Empleado
└── Administrador
```

#### Jerarquía de Vehículos
```
Vehiculo (abstracta)
├── Automovil
├── Motocicleta
└── Camion
```

### Principios de Diseño Aplicados

1. **Herencia**: Todas las clases heredan de clases base abstractas
2. **Polimorfismo**: Métodos como `get_tipo_usuario()` y `get_tipo_vehiculo()`
3. **Encapsulamiento**: Atributos privados y métodos públicos
4. **Separación de Responsabilidades**: UI, lógica de negocio y datos separados
5. **Inyección de Dependencias**: Configuración y gestor de datos inyectados

## Cómo Agregar Nuevos Tipos de Vehículos

### 1. Crear la Nueva Clase
En `models/vehiculo.py`, agregar:

```python
class NuevoVehiculo(Vehiculo):
    def __init__(self, id_vehiculo, marca, modelo, año, color, precio, 
                 nuevo_atributo, estado="disponible"):
        super().__init__(id_vehiculo, marca, modelo, año, color, precio, estado)
        self.nuevo_atributo = nuevo_atributo
    
    def get_tipo_vehiculo(self):
        return "nuevo_vehiculo"
    
    def get_atributos_especificos(self):
        return {
            'nuevo_atributo': self.nuevo_atributo
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            id_vehiculo=data['id_vehiculo'],
            marca=data['marca'],
            modelo=data['modelo'],
            año=int(data['año']),
            color=data['color'],
            precio=float(data['precio']),
            nuevo_atributo=data.get('nuevo_atributo', ''),
            estado=data.get('estado', 'disponible')
        )
```

### 2. Actualizar el Factory Method
En la clase `Vehiculo`, agregar al método `from_dict`:

```python
elif tipo_vehiculo == 'nuevo_vehiculo':
    return NuevoVehiculo.from_dict(data)
```

### 3. Actualizar Filtros
En `models/concesionaria.py`, agregar filtros específicos en `filtrar_vehiculos`:

```python
elif isinstance(vehiculo, NuevoVehiculo):
    if filtros.get('nuevo_atributo') and vehiculo.nuevo_atributo != filtros['nuevo_atributo']:
        vehiculos.remove(vehiculo)
        continue
```

### 4. Actualizar Interfaz
En `src/ui/catalog_window.py`, agregar filtros específicos:

```python
def setup_nuevo_vehiculo_filters(self):
    # Implementar filtros específicos
    pass
```

## Cómo Agregar Nuevos Tipos de Usuarios

### 1. Crear la Nueva Clase
En `models/persona.py`, agregar:

```python
class NuevoUsuario(Persona):
    def __init__(self, id_persona, nombre, apellido, email, telefono, 
                 nuevo_atributo):
        super().__init__(id_persona, nombre, apellido, email, telefono)
        self.nuevo_atributo = nuevo_atributo
    
    def get_tipo_usuario(self):
        return "nuevo_usuario"
    
    def to_dict(self):
        data = super().to_dict()
        data['nuevo_atributo'] = self.nuevo_atributo
        return data
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            id_persona=data['id_persona'],
            nombre=data['nombre'],
            apellido=data['apellido'],
            email=data['email'],
            telefono=data['telefono'],
            nuevo_atributo=data.get('nuevo_atributo', '')
        )
```

### 2. Actualizar Autenticación
En `models/concesionaria.py`, agregar al método `autenticar_usuario`:

```python
elif id_usuario.startswith('4'):  # Nuevo prefijo
    return self.nuevo_usuarios.get(id_usuario)
```

### 3. Crear Interfaz de Usuario
Crear `src/ui/nuevo_usuario_window.py` siguiendo el patrón de las otras ventanas.

### 4. Actualizar Navegación
En `src/ui/main_window.py`, agregar:

```python
elif tipo_usuario == "nuevo_usuario":
    self.show_nuevo_usuario_interface()
```

## Funcionalidades Avanzadas

### Filtros Avanzados
- Filtros por todos los atributos de vehículos
- Filtros específicos según tipo de vehículo
- Búsqueda por hash (marca/modelo)
- Filtros combinables con lógica AND

### Sistema de Transacciones
- Registro completo de compras/ventas
- Cálculo automático de comisiones (5%)
- Historial filtrable por usuario
- Persistencia en CSV

### Dashboard Administrativo
- Métricas en tiempo real
- Gráficos interactivos con matplotlib
- KPIs calculados automáticamente
- Consultas avanzadas tipo "Query by Example"

## Persistencia de Datos

### Archivos CSV
- `users.csv`: Usuarios del sistema
- `vehicles.csv`: Catálogo de vehículos
- `transactions.csv`: Historial de transacciones

### Estructura de Datos
Los archivos CSV se generan automáticamente con encabezados apropiados y se mantienen sincronizados con el estado del sistema.

## Configuración

### Archivo de Configuración
`utils/config.py` contiene:
- Paleta de colores
- Configuración de fuentes
- Rutas de archivos
- Configuración de la aplicación

### Personalización
Para cambiar colores, fuentes o configuraciones, modificar el archivo `utils/config.py`.

## Mantenimiento y Escalabilidad

### Código Limpio
- Comentarios y docstrings completos
- Nombres descriptivos de variables y métodos
- Separación clara de responsabilidades
- Código modular y reutilizable

### Fácil Mantenimiento
- Estructura clara y organizada
- Dependencias mínimas
- Código autodocumentado
- Patrones de diseño consistentes

### Escalabilidad
- Arquitectura modular permite agregar funcionalidades fácilmente
- Sistema de plugins implícito a través de herencia
- Configuración centralizada
- Separación de UI y lógica de negocio

## Troubleshooting

### Problemas Comunes

1. **Error de importación de matplotlib**
   ```bash
   pip install matplotlib
   ```

2. **Archivos CSV no encontrados**
   - Los archivos se crean automáticamente en la primera ejecución
   - Verificar permisos de escritura en el directorio

3. **Error de autenticación**
   - Usar IDs de ejemplo: 1001, 2001, 3001
   - Verificar formato de ID (1xxx, 2xxx, 3xxx)

### Logs y Debugging
El sistema incluye manejo de errores robusto con mensajes informativos para facilitar la depuración.

## Contribución

Para contribuir al proyecto:
1. Seguir la arquitectura existente
2. Mantener la modularidad
3. Agregar documentación
4. Probar funcionalidades nuevas
5. Seguir las convenciones de nomenclatura

## Licencia

Este proyecto es de uso educativo y demostrativo.

---

**Desarrollado con ❤️ usando Python, Tkinter y POO** 