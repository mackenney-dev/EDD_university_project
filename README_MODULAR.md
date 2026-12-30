# Concesionaria - Sistema Modular Refactorizado

## 🚀 Descripción General

Este es un sistema de gestión completo para concesionarias de vehículos desarrollado en Python con Tkinter. Esta versión refactorizada implementa una arquitectura modular avanzada con soporte para Parquet, análisis de búsqueda y comparación de rendimiento.

## ✨ Nuevas Características

### 🔄 Migración a Parquet
- **Conversión automática** de archivos CSV a formato Parquet
- **Optimización de tipos de datos** para mejor rendimiento
- **Compresión inteligente** con múltiples algoritmos (snappy, gzip, brotli)
- **Validación de integridad** durante la migración
- **Backups automáticos** de archivos originales

### 🔍 Sistema de Búsqueda Avanzado
- **Índices hash** para búsquedas O(1)
- **Múltiples algoritmos** de búsqueda (hash, lineal, B-tree)
- **Análisis de rendimiento** en tiempo real
- **Comparación de algoritmos** con métricas detalladas
- **Recomendaciones automáticas** de optimización

### 📊 Análisis de Rendimiento
- **Comparación CSV vs Parquet** con métricas de tiempo
- **Estadísticas detalladas** de archivos y consultas
- **Reportes automáticos** de rendimiento
- **Visualización de datos** con gráficos interactivos

### 🏗️ Arquitectura Modular
- **Separación clara** de responsabilidades
- **Componentes reutilizables** y extensibles
- **Inyección de dependencias** para mejor testabilidad
- **Interfaces unificadas** para diferentes tipos de datos

## 📁 Estructura del Proyecto

```
concesionaria/
├── main_modular.py              # Sistema principal refactorizado
├── test_modular_system.py       # Script de pruebas del sistema
├── main_compact.py              # Sistema original (legacy)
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
│   │   ├── data_manager.py     # Gestor dual CSV/Parquet
│   │   ├── search_engine.py    # Motor de búsqueda con índices hash
│   │   ├── search_analyzer.py  # Analizador de rendimiento
│   │   ├── parquet_manager.py  # Gestor especializado de Parquet
│   │   └── migrations.py       # Sistema de migración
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
├── data/                       # Archivos de datos
│   ├── users.csv               # Usuarios (CSV)
│   ├── vehicles.csv            # Vehículos (CSV)
│   ├── transactions.csv        # Transacciones (CSV)
│   ├── parquet/                # Archivos Parquet
│   │   ├── users.parquet
│   │   ├── vehicles.parquet
│   │   └── transactions.parquet
│   └── backup/                 # Backups automáticos
├── assets/                     # Recursos
│   └── images/
│       └── vehicles/
└── README_MODULAR.md           # Este archivo
```

## 🛠️ Instalación y Configuración

### Requisitos Previos
- Python 3.8 o superior
- Tkinter (incluido con Python)

### Instalación de Dependencias
```bash
pip install -r requirements.txt
```

### Dependencias Principales
```
matplotlib>=3.5.0      # Gráficos y visualizaciones
pandas>=2.0.0          # Manipulación de datos
pyarrow>=12.0.0        # Soporte para Parquet
plotly>=5.15.0         # Gráficos interactivos
numpy>=1.24.0          # Operaciones numéricas
```

## 🚀 Uso del Sistema

### Ejecutar Sistema Principal
```bash
python main_modular.py
```

### Ejecutar Pruebas del Sistema
```bash
python test_modular_system.py
```

### Ejecutar Sistema Original
```bash
python main_compact.py
```

## 🔧 Funcionalidades Principales

### 1. Migración a Parquet
El sistema puede migrar automáticamente archivos CSV a formato Parquet:

```python
from src.data.parquet_manager import ParquetManager

# Inicializar gestor
parquet_manager = ParquetManager()

# Migrar todos los archivos
resultados = parquet_manager.migrar_todos_los_csv()

# Verificar estado
estado = parquet_manager.verificar_migracion_completa()
```

### 2. Análisis de Búsqueda
Análisis completo de rendimiento de algoritmos de búsqueda:

```python
from src.data.search_analyzer import SearchAnalyzer
from src.data.search_engine import HashSearchEngine

# Inicializar componentes
search_engine = HashSearchEngine()
analyzer = SearchAnalyzer(search_engine)

# Realizar análisis
resultados = analyzer.analizar_rendimiento_completo(vehiculos_df, consultas)

# Generar reporte
analyzer.guardar_reporte(resultados, "reporte.txt")
```

### 3. Gestión Dual de Datos
Soporte para CSV y Parquet simultáneamente:

```python
from src.data.data_manager import DataManager

# Usar Parquet (recomendado)
data_manager = DataManager(use_parquet=True)

# Usar CSV
data_manager = DataManager(use_parquet=False)
```

## 📊 Tipos de Usuarios

### 👤 Cliente (ID: 1xxx)
- **Explorar catálogo** de vehículos
- **Filtrar y buscar** vehículos
- **Comprar vehículos** con proceso simplificado
- **Ver historial** de compras

### 👨‍💼 Empleado (ID: 2xxx)
- **Acceso al catálogo** para ventas
- **Ver historial** de ventas propias
- **Consultar información** de clientes
- **Gestionar comisiones** automáticas

### 👨‍💻 Administrador (ID: 3xxx)
- **Dashboard completo** con 4 paneles
- **KPIs y métricas** financieras
- **Gráficos y visualizaciones** interactivas
- **Consultas avanzadas** (Query by Example)

## 🚗 Tipos de Vehículos

### 🚙 Automóviles
- Marca, modelo, año, color, precio
- Puertas, combustible, transmisión
- Aire acondicionado, kilometraje

### 🏍️ Motocicletas
- Marca, modelo, año, color, precio
- Cilindrada, manubrio, tipo de moto
- Capacidad de tanque

### 🚛 Camiones
- Marca, modelo, año, color, precio
- Capacidad de carga, ejes
- Tipo de camión, altura máxima

## 🔍 Algoritmos de Búsqueda

### Hash Simple
- **Complejidad**: O(1)
- **Uso**: Búsquedas exactas por atributo
- **Ventajas**: Extremadamente rápido

### Hash Combinado
- **Complejidad**: O(n) donde n es el número de criterios
- **Uso**: Múltiples criterios simultáneos
- **Ventajas**: Intersección eficiente de resultados

### Hash por Rangos
- **Complejidad**: O(k) donde k es el número de valores en rango
- **Uso**: Búsquedas por rangos de precio, año, etc.
- **Ventajas**: Optimizado para consultas de rango

### Búsqueda Lineal
- **Complejidad**: O(n)
- **Uso**: Comparación de rendimiento
- **Ventajas**: Simple y confiable

## 📈 Métricas de Rendimiento

### Comparación CSV vs Parquet
- **Tiempo de lectura** por archivo
- **Tamaño de archivo** y compresión
- **Mejora de rendimiento** en porcentaje
- **Verificación de consistencia**

### Análisis de Búsqueda
- **Tiempo promedio** por algoritmo
- **Número de consultas** procesadas
- **Mejora de rendimiento** vs búsqueda lineal
- **Porcentaje de consistencia** de resultados

## 🛠️ Configuración Avanzada

### Configuración de Parquet
```python
# Compresión personalizada
parquet_manager.migrar_csv_a_parquet(
    archivo_csv="vehicles.csv",
    compression="snappy",  # snappy, gzip, brotli
    row_group_size=10000
)
```

### Configuración de Búsqueda
```python
# Personalizar índices
search_engine.construir_indices(vehiculos_df)

# Configurar cache
search_engine.max_cache_size = 2000
```

### Configuración de Logging
```python
import logging

# Configurar nivel de logging
logging.basicConfig(level=logging.INFO)

# Logging específico por módulo
logger = logging.getLogger(__name__)
```

## 🧪 Pruebas y Validación

### Ejecutar Todas las Pruebas
```bash
python test_modular_system.py
```

### Pruebas Individuales
```python
# Prueba de migración
test_parquet_migration()

# Prueba de análisis
test_search_analysis()

# Prueba de rendimiento
test_performance_comparison()

# Prueba de estadísticas
test_system_statistics()
```

## 📊 Reportes y Estadísticas

### Reporte de Análisis de Búsqueda
- Estadísticas generales de rendimiento
- Comparación detallada por consulta
- Recomendaciones de optimización
- Métricas de consistencia

### Estadísticas de Archivos
- Tamaño y compresión de archivos
- Número de filas y columnas
- Tipos de datos optimizados
- Fecha de última modificación

### Estadísticas del Sistema
- Rendimiento de algoritmos de búsqueda
- Uso de cache y memoria
- Tiempo promedio de consultas
- Métricas de escalabilidad

## 🔧 Mantenimiento

### Limpieza de Cache
```python
search_engine.limpiar_cache()
search_analyzer.limpiar_historial()
```

### Limpieza de Backups
```python
parquet_manager.limpiar_backups_antiguos(dias=30)
```

### Verificación de Integridad
```python
# Verificar migración completa
estado = parquet_manager.verificar_migracion_completa()

# Verificar integridad de archivos
integro = parquet_manager._verificar_integridad(csv_path, parquet_path)
```

## 🚀 Optimizaciones Implementadas

### Optimización de Tipos de Datos
- **Conversión automática** de tipos numéricos
- **Categorización** de columnas de texto
- **Optimización de fechas** con timezone
- **Compresión inteligente** por tipo de dato

### Optimización de Índices
- **Índices hash** por atributo común
- **Índices específicos** por tipo de vehículo
- **Índices por rangos** para consultas numéricas
- **Cache inteligente** de resultados frecuentes

### Optimización de Rendimiento
- **Lazy loading** de datos
- **Compresión selectiva** por archivo
- **Paralelización** de operaciones de migración
- **Optimización de memoria** con generadores

## 🔒 Seguridad y Validación

### Validación de Datos
- **Verificación de tipos** en tiempo de ejecución
- **Validación de rangos** para valores numéricos
- **Sanitización** de datos de entrada
- **Verificación de integridad** post-migración

### Manejo de Errores
- **Logging detallado** de errores
- **Recuperación automática** de fallos
- **Rollback** de operaciones fallidas
- **Notificaciones** de estado del sistema

## 📚 Documentación Adicional

### Archivos de Documentación
- `README.md` - Documentación del sistema original
- `DEMO.md` - Guía de demostración
- `requirements.txt` - Dependencias del proyecto

### Ejemplos de Uso
- `test_modular_system.py` - Ejemplos completos de uso
- `main_modular.py` - Sistema principal con interfaz
- `main_compact.py` - Sistema original para comparación

## 🤝 Contribución

### Estructura de Contribución
1. **Fork** del repositorio
2. **Crear rama** para nueva funcionalidad
3. **Implementar** cambios con pruebas
4. **Ejecutar** pruebas completas
5. **Crear Pull Request** con documentación

### Estándares de Código
- **PEP 8** para estilo de código
- **Type hints** para todas las funciones
- **Docstrings** completos para clases y métodos
- **Tests unitarios** para nueva funcionalidad

## 📞 Soporte

### Problemas Comunes
1. **Error de dependencias**: Ejecutar `pip install -r requirements.txt`
2. **Error de migración**: Verificar permisos de escritura en directorio data/
3. **Error de búsqueda**: Verificar que los datos estén cargados correctamente
4. **Error de interfaz**: Verificar que Tkinter esté instalado

### Logs y Debugging
- **Logs detallados** en consola durante ejecución
- **Archivos de reporte** generados automáticamente
- **Métricas de rendimiento** disponibles en tiempo real
- **Validación de datos** con mensajes informativos

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver el archivo LICENSE para más detalles.

## 🎯 Roadmap

### Próximas Características
- [ ] **Soporte para bases de datos** (PostgreSQL, MySQL)
- [ ] **API REST** para integración externa
- [ ] **Sistema de notificaciones** en tiempo real
- [ ] **Análisis predictivo** de ventas
- [ ] **Integración con servicios** de pago
- [ ] **Sistema de reportes** avanzado
- [ ] **Backup automático** en la nube
- [ ] **Interfaz web** complementaria

### Mejoras Técnicas
- [ ] **Microservicios** para escalabilidad
- [ ] **Docker** para despliegue
- [ ] **CI/CD** automatizado
- [ ] **Monitoreo** avanzado
- [ ] **Tests de integración** completos
- [ ] **Documentación API** automática

---

**Concesionaria - Sistema Modular**  
*Desarrollado con ❤️ en Python*  
*Versión: 2.0 - Refactorizada*  
*Fecha: 2024* 