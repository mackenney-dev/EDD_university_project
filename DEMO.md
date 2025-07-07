# Demo - ChileAutos Sistema de Concesionaria

## 🚀 Inicio Rápido

### 1. Ejecutar el Sistema
```bash
python main_compact.py
```

### 2. Datos de Acceso
El sistema incluye usuarios de ejemplo para probar todas las funcionalidades:

#### 👤 Cliente
- **ID**: 1001
- **Usuario**: Juan Pérez
- **Funcionalidades**: Explorar catálogo, comprar vehículos, ver historial

#### 👨‍💼 Empleado
- **ID**: 2001
- **Usuario**: Ana Martínez
- **Funcionalidades**: Vender vehículos, ver historial de ventas, consultar clientes

#### 👨‍💻 Administrador
- **ID**: 3001
- **Usuario**: Roberto Mendoza
- **Funcionalidades**: Dashboard completo, KPIs, gráficos, consultas avanzadas

## 🎯 Funcionalidades por Usuario

### Cliente (ID: 1001, 1002, 1003)

#### Catálogo de Vehículos
- **Explorar**: Ver todos los vehículos disponibles
- **Filtros**: Por marca, modelo, año, color, precio, tipo
- **Búsqueda**: Rápida por marca o modelo
- **Compra**: Proceso simple de un clic

#### Historial de Compras
- **Ver transacciones**: Todas las compras realizadas
- **Filtros**: Por tipo de vehículo, fecha
- **Detalles**: Información completa de cada compra

### Empleado (ID: 2001, 2002, 2003)

#### Venta de Vehículos
- **Catálogo**: Acceso completo para ventas
- **Selección de cliente**: Interfaz para elegir cliente
- **Proceso de venta**: Registro automático de transacción
- **Comisiones**: Cálculo automático (5%)

#### Historial de Ventas
- **Mis ventas**: Solo las ventas propias
- **Filtros**: Por tipo de vehículo, fecha
- **Comisiones**: Total acumulado visible

#### Consulta de Clientes
- **Lista completa**: Todos los clientes registrados
- **Búsqueda**: Por nombre, email, ID
- **Información**: Datos de contacto completos

### Administrador (ID: 3001)

#### 📊 Dashboard - Resumen General
- **Métricas principales**: Total vehículos, disponibles, vendidos
- **Ventas totales**: Monto total de ventas
- **Comisiones**: Total de comisiones generadas
- **Transacciones recientes**: Últimas 20 transacciones

#### 📈 KPIs y Estadísticas
- **Tasa de venta**: Porcentaje de vehículos vendidos
- **Ticket promedio**: Monto promedio por venta
- **Comisión promedio**: Comisión promedio por venta
- **Estadísticas detalladas**: Por tipo de vehículo y empleado

#### 📊 Gráficos
- **Ventas por mes**: Gráfico de barras
- **Distribución de vehículos**: Gráfico de pastel
- **Visualizaciones interactivas**: Con matplotlib

#### 🔍 Query by Example
- **Filtros avanzados**: Por tipo, cliente, empleado, fecha, monto
- **Consultas personalizadas**: Combinación de múltiples criterios
- **Resultados en tiempo real**: Tabla actualizable

## 🚗 Tipos de Vehículos Disponibles

### Automóviles
- **Toyota Corolla 2022**: $25,000,000 - Blanco, 4 puertas, gasolina
- **Honda Civic 2021**: $22,000,000 - Negro, 4 puertas, gasolina
- **Nissan Sentra 2023**: $23,000,000 - Gris, 4 puertas, gasolina

### Motocicletas
- **Yamaha YZF-R3 2022**: $8,000,000 - Azul, 321cc
- **Honda CBR 600RR 2021**: $12,000,000 - Rojo, 599cc

### Camiones
- **Volvo FH16 2020**: $45,000,000 - Blanco, 20,000kg, 3 ejes
- **Scania R500 2021**: $52,000,000 - Azul, 25,000kg, 3 ejes

## 🎮 Flujos de Uso

### Flujo de Compra (Cliente)
1. **Login**: Usar ID 1001, 1002 o 1003
2. **Explorar catálogo**: Ver vehículos disponibles
3. **Aplicar filtros**: Buscar vehículo específico
4. **Comprar**: Hacer clic en "Comprar"
5. **Confirmar**: Aceptar la compra
6. **Ver historial**: Revisar transacción en "Mi Historial"

### Flujo de Venta (Empleado)
1. **Login**: Usar ID 2001, 2002 o 2003
2. **Explorar catálogo**: Ver vehículos disponibles
3. **Seleccionar vehículo**: Hacer clic en "Vender"
4. **Elegir cliente**: Seleccionar de la lista
5. **Confirmar venta**: Aceptar la transacción
6. **Ver comisión**: Revisar en "Mis Ventas"

### Flujo Administrativo
1. **Login**: Usar ID 3001
2. **Dashboard**: Revisar métricas generales
3. **KPIs**: Analizar indicadores de rendimiento
4. **Gráficos**: Visualizar tendencias
5. **Consultas**: Usar filtros avanzados
6. **Análisis**: Generar reportes personalizados

## 🔧 Características Técnicas

### Filtros Avanzados
- **Básicos**: Marca, modelo, año, color, precio
- **Específicos por tipo**: Puertas/combustible (auto), cilindrada (moto), carga/ejes (camión)
- **Combinables**: Múltiples filtros simultáneos
- **Búsqueda**: Por hash (marca/modelo)

### Sistema de Transacciones
- **Registro completo**: Fecha, tipo, participantes, monto
- **Comisiones automáticas**: 5% para empleados
- **Persistencia**: Almacenamiento en CSV
- **Historial**: Filtrable por usuario

### Interfaz de Usuario
- **Responsiva**: Se adapta al tamaño de ventana
- **Navegación clara**: Botones para volver al menú
- **Mensajes informativos**: Confirmaciones y errores
- **Diseño profesional**: Colores y fuentes consistentes

## 📁 Estructura de Datos

### Archivos CSV Generados
- `data/users.csv`: Usuarios del sistema
- `data/vehicles.csv`: Catálogo de vehículos
- `data/transactions.csv`: Historial de transacciones

### Formato de Datos
Los archivos se crean automáticamente con encabezados apropiados y se mantienen sincronizados con el estado del sistema.

## 🎯 Casos de Uso

### Caso 1: Cliente Explora y Compra
1. Login como cliente (1001)
2. Explorar catálogo
3. Filtrar por marca "Toyota"
4. Comprar Toyota Corolla
5. Ver confirmación
6. Revisar historial

### Caso 2: Empleado Realiza Venta
1. Login como empleado (2001)
2. Ir a catálogo
3. Seleccionar Honda Civic
4. Elegir cliente Juan Pérez
5. Confirmar venta
6. Ver comisión generada

### Caso 3: Administrador Analiza Datos
1. Login como administrador (3001)
2. Revisar métricas en dashboard
3. Analizar KPIs de ventas
4. Ver gráficos de distribución
5. Ejecutar consulta por fecha
6. Generar reporte personalizado

## 🔍 Troubleshooting

### Problemas Comunes
1. **Error de login**: Verificar formato de ID (1xxx, 2xxx, 3xxx)
2. **No hay vehículos**: Los datos se crean automáticamente
3. **Error de gráficos**: Instalar matplotlib (`pip install matplotlib`)

### Logs y Debugging
- Mensajes de error informativos
- Validación de datos en tiempo real
- Manejo robusto de excepciones
