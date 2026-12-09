# Sistema de Inventario de Supermercado

## 1. Descripción del proyecto

El proyecto consiste en el desarrollo de una aplicación web para la gestión del inventario de un supermercado. Permite administrar los productos registrados, consultar sus fichas detalladas y realizar operaciones de creación, consulta, edición y eliminación (CRUD), almacenando la información en MongoDB Atlas.

Además, facilita la búsqueda y organización de productos mediante filtros combinados por nombre, categoría y rango de precios. También incorpora funcionalidades para el control de stock, el resumen de métricas del inventario, el ordenamiento y la paginación del catálogo, y la exportación de información en formato CSV.

## 2. Objetivos

- Desarrollar una aplicación web modular utilizando Flask para gestionar productos de un supermercado.
- Implementar operaciones de registro, consulta, edición y eliminación de productos.
- Gestionar imágenes mediante carga local, URL externa o imagen predeterminada.
- Permitir la búsqueda de productos por nombre y la aplicación de filtros por categoría y rango de precios.
- Almacenar y consultar la información utilizando MongoDB Atlas.
- Facilitar el control del inventario mediante métricas, alertas y ajustes rápidos de stock.
- Mejorar la consulta del catálogo mediante ordenamiento dinámico y paginación.
- Permitir la exportación de los productos y de los resultados filtrados en formato CSV.

## 3. Tecnologías utilizadas

- **Python 3:** lenguaje de programación principal.
- **Flask:** framework web para el desarrollo de la aplicación.
- **MongoDB Atlas:** base de datos NoSQL alojada en la nube.
- **PyMongo:** biblioteca para la conexión y comunicación con MongoDB.
- **Certifi:** gestión de certificados para conexiones seguras.
- **HTML5 y Jinja2:** desarrollo de las vistas y plantillas dinámicas.
- **Bootstrap 5.3 y Bootstrap Icons:** diseño y componentes de la interfaz.
- **Git y GitHub:** control de versiones y trabajo colaborativo.

## 4. Estructura del proyecto

```text
GrupoAlegria-/
│
├── app.py                      # Punto de entrada de la aplicación
├── database.py                 # Conexión con MongoDB Atlas
├── seed_products.py            # Script para cargar 15 productos de prueba
├── requirements.txt            # Dependencias del proyecto
├── README.md                   # Documentación del proyecto
│
├── models/
│   └── product.py              # Modelo Product y categorías
│
├── routes/
│   └── products.py             # Rutas, operaciones CRUD, filtros y funcionalidades del inventario
│
├── static/
│   ├── img/
│   │   └── default-product.png # Imagen predeterminada
│   └── uploads/                # Imágenes cargadas
│
└── templates/
    ├── base.html               # Plantilla principal
    ├── index.html              # Listado y filtros de productos
    ├── product_form.html       # Formulario de registro
    ├── detail.html             # Detalle del producto
    ├── product_edit.html       # Formulario de edición
    └── delete_confirm.html     # Confirmación de eliminación
```

## 5. Funcionalidades del sistema

### Gestión de productos

- **Listado de productos:** visualización de los productos registrados, incluyendo nombre, categoría, precio, stock e imagen.
- **Registro de productos:** formulario para ingresar nuevos productos con validaciones de datos.
- **Detalle de productos:** consulta de la información completa de cada producto.
- **Edición de productos:** modificación de los datos de productos existentes.
- **Eliminación de productos:** confirmación antes de eliminar un producto de la base de datos.

### Gestión de imágenes

- Carga de imágenes desde el equipo.
- Uso de URL externas para las imágenes.
- Visualización de una imagen predeterminada cuando no se proporciona otra imagen.

### Búsqueda y filtros (A10 y A11)

- Búsqueda de productos por nombre.
- Filtrado por categoría.
- Filtrado mediante precio mínimo y máximo.
- Combinación de diferentes criterios de búsqueda.
- Opción para limpiar los filtros aplicados.

### A13. Dashboard de métricas y resumen de inventario

- Visualización de cuatro indicadores en la parte superior del inventario: total de productos registrados, valor monetario total del stock, productos con stock bajo y productos agotados.
- Cálculo de las métricas a partir de los documentos de la colección `products`.
- Presentación de los indicadores mediante tarjetas de resumen en la interfaz.
- Actualización de los indicadores al volver a consultar el listado después de registrar, editar o eliminar productos.

### A14. Ajuste rápido de stock (+1 / -1) desde el listado

- Botones para aumentar o disminuir una unidad de stock directamente desde la tabla principal.
- Actualización del stock mediante operaciones de MongoDB con `$inc`.
- Validación para impedir que la cantidad disponible disminuya por debajo de cero.
- Mensajes Flash para informar el resultado de la operación.

### A15. Ordenamiento dinámico de productos y paginación

- Ordenamiento del listado por nombre, precio o cantidad en stock.
- Opciones ascendentes y descendentes para cada criterio.
- Visualización de 10 productos por página.
- Navegación entre páginas mediante controles de paginación.
- Conservación de los filtros activos al cambiar de página.
- Uso de `sort()`, `skip()` y `limit()` de PyMongo para consultar los resultados.

### A16. Exportación de inventario a archivo CSV (Excel)

- Descarga del listado de productos en formato `.csv`.
- Inclusión de los datos del inventario en un archivo que puede abrirse con Excel.
- Uso de codificación UTF-8 con BOM para favorecer la correcta lectura de tildes y caracteres especiales.

### A17. Filtro rápido y alertas de stock bajo y agotados

- Filtro para visualizar todos los productos, los que tienen stock bajo o los que están agotados.
- Identificación de productos agotados cuando `stock = 0`.
- Identificación de stock bajo para cantidades de hasta 5 unidades, según el umbral configurado.
- Indicadores visuales de estado en el listado.
- Aviso en la parte superior cuando existen productos agotados.

## 6. Instalación y ejecución

### Requisitos previos

- Python 3.10 o superior.
- Git instalado.
- Acceso a internet.
- Una base de datos configurada en MongoDB Atlas.

### 6.1. Clonar el repositorio

```bash
git clone https://github.com/marsaaavedora/GrupoAlegria-.git
cd GrupoAlegria-
```

### 6.2. Crear el entorno virtual

```bash
python -m venv .venv
```

### 6.3. Activar el entorno virtual

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

### 6.4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 6.5. Configurar la conexión a MongoDB

La aplicación utiliza MongoDB Atlas.

Antes de ejecutar el sistema, se debe configurar la variable de entorno `MONGO_URI` con la URI de conexión de MongoDB Atlas. No se deben publicar credenciales ni contraseñas en el repositorio. El archivo `.env.example` sirve como referencia para la configuración local.

La base de datos utilizada por el proyecto es:

```text
supermercado_db
```

### 6.6. Cargar productos de prueba (opcional)

El proyecto incluye el archivo `seed_products.py`, que permite registrar o actualizar 15 productos de ejemplo en la colección `products`.

Para ejecutar el script:

```bash
python seed_products.py
```

El script utiliza operaciones de actualización con inserción automática para evitar duplicar los productos de ejemplo cuando se ejecuta nuevamente.

### 6.7. Ejecutar la aplicación

```bash
python app.py
```

Abrir la siguiente dirección en el navegador:

http://127.0.0.1:4000

## 7. Equipo de desarrollo (Grupo Alegría)

- **Gabriel Arce**
- **Mariel Saavedra**
- **Dania Cano**
- **Josué Trujillo Lozada**
- **Yara Abigail Cadima Ortuño**

## 8. Historias de usuario de la iteración

Las siguientes historias se incorporaron al tablero de Trello para ampliar las funcionalidades del sistema:

| Historia | Funcionalidad |
|---|---|
| A13 | Dashboard de métricas y resumen de inventario |
| A14 | Ajuste rápido de stock (+1 / -1) desde el listado |
| A15 | Ordenamiento dinámico de productos y paginación |
| A16 | Exportación de inventario a archivo CSV (Excel) |
| A17 | Filtro rápido y alertas de stock bajo y agotados |

## 9. Repositorio y video demostrativo

- **Repositorio GitHub:** https://github.com/marsaaavedora/GrupoAlegria-
- **Video demostrativo:** https://youtu.be/eXJkQD6Q0p0?si=RSqpxGl_bEF90a93
