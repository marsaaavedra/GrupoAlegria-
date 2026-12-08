# Sistema de Inventario de Supermercado

## 1. Descripción del proyecto

El proyecto consiste en el desarrollo de una aplicación web para la gestión del inventario de un supermercado. Permite administrar los productos registrados, consultar sus fichas detalladas y realizar operaciones de creación, consulta, edición y eliminación (CRUD), almacenando la información en MongoDB Atlas.

Además, facilita la búsqueda y organización de productos mediante filtros combinados por nombre, categoría y rango de precios. También incorpora funcionalidades para el control de stock, visualización de métricas del inventario, ordenamiento y paginación del catálogo, y exportación de información en formato CSV.

## 2. Objetivos

- Desarrollar una aplicación web modular utilizando Flask para gestionar productos de un supermercado.
- Implementar operaciones de registro, consulta, edición y eliminación de productos.
- Gestionar imágenes mediante carga local, URL externa o imagen predeterminada.
- Permitir la búsqueda de productos por nombre y la aplicación de filtros por categoría y rango de precios.
- Almacenar y consultar la información utilizando MongoDB Atlas.
- Facilitar el control del inventario mediante indicadores, alertas y ajustes rápidos de stock.
- Mejorar la consulta del catálogo mediante opciones de ordenamiento y paginación.
- Permitir la exportación de información del inventario en formato CSV.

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
│   └── products.py             # Rutas, operaciones CRUD y funcionalidades del inventario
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

### 5.1. Gestión de productos

- **Listado de productos:** visualización de los productos registrados, incluyendo nombre, categoría, precio, stock e imagen.
- **Registro de productos:** formulario para ingresar nuevos productos con validaciones de datos.
- **Detalle de productos:** consulta de la información completa de cada producto.
- **Edición de productos:** modificación de los datos de productos existentes.
- **Eliminación de productos:** confirmación antes de eliminar un producto de la base de datos.

### 5.2. Gestión de imágenes

- Carga de imágenes desde el equipo.
- Uso de URL externas para las imágenes.
- Visualización de una imagen predeterminada cuando no se proporciona otra imagen.

### 5.3. A10 – Búsqueda por nombre y categoría

- Búsqueda de productos por nombre.
- Filtrado por categoría.
- Búsqueda sin distinguir entre mayúsculas y minúsculas.
- Combinación de diferentes criterios de búsqueda.
- Conservación de los valores de búsqueda seleccionados.

### 5.4. A11 – Filtros por rango de precios

- Filtrado mediante precio mínimo y máximo.
- Utilización de los operadores `$gte` y `$lte` de MongoDB.
- Combinación con los filtros de nombre y categoría.
- Validación de los valores ingresados.
- Opción para limpiar los filtros aplicados.

### 5.5. A13 – Dashboard de métricas y resumen de inventario

- Visualización del total de productos registrados.
- Cálculo del valor monetario total del stock.
- Identificación de productos con stock bajo.
- Identificación de productos agotados.
- Presentación de las cuatro métricas mediante tarjetas de resumen en la parte superior del inventario.
- Cálculo de los indicadores mediante operaciones de agregación sobre la colección `products` de MongoDB.

### 5.6. A14 – Ajuste rápido de stock (+1 / -1)

- Incorporación de botones para aumentar o disminuir una unidad de stock directamente desde el listado.
- Actualización de las cantidades mediante el operador `$inc` de MongoDB.
- Validación para impedir que el stock disminuya por debajo de cero.
- Mensajes Flash para confirmar el resultado de las operaciones.

### 5.7. A15 – Ordenamiento dinámico de productos y paginación

- Ordenamiento de productos por nombre, precio y cantidad en stock.
- Opciones de orden ascendente y descendente.
- Visualización de 10 productos por página.
- Navegación entre las páginas del catálogo.
- Conservación de los filtros activos al cambiar de página.
- Utilización de los métodos `sort()`, `skip()` y `limit()` de PyMongo.

### 5.8. A16 – Exportación de inventario a archivo CSV

- Descarga del listado de productos en formato `.csv`, compatible con Excel.
- Aplicación de los filtros activos para exportar únicamente los productos correspondientes a la búsqueda.
- Inclusión de la información de los productos en el archivo exportado.
- Utilización de codificación UTF-8 con BOM para favorecer la correcta visualización de tildes y caracteres especiales.

### 5.9. A17 – Filtro rápido y alertas de stock bajo y agotados

- Filtro para visualizar todos los productos, los que tienen stock bajo o los que están agotados.
- Identificación de productos agotados cuando el stock es igual a cero.
- Identificación de productos con stock bajo, entre 1 y 5 unidades.
- Incorporación de indicadores visuales de estado en la tabla de productos.
- Visualización de un aviso superior cuando existen productos agotados en el inventario.

## 6. Instalación y ejecución

### Requisitos previos

- Python 3.10 o superior.
- Git instalado.
- Acceso a internet.
- Una base de datos configurada en MongoDB Atlas.

### 6.1. Clonar el repositorio

```powershell
git clone https://github.com/marsaaavedra/GrupoAlegria-.git
cd GrupoAlegria-
```

### 6.2. Crear el entorno virtual

```powershell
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

```powershell
python -m pip install -r requirements.txt
```

### 6.5. Configurar la conexión a MongoDB

La aplicación utiliza MongoDB Atlas. Antes de ejecutar el sistema, se debe configurar la URI de conexión en `database.py`, utilizando las credenciales del usuario de base de datos y el clúster correspondiente.

No se deben publicar credenciales ni contraseñas reales en el repositorio.

La base de datos utilizada por el proyecto es:

```text
supermercado_db
```

### 6.6. Cargar productos de prueba (opcional)

El proyecto incluye el archivo `seed_products.py`, que permite registrar o actualizar 15 productos de ejemplo en la colección `products`.

Para ejecutar el script:

```powershell
python seed_products.py
```

El script utiliza operaciones de actualización con inserción automática para evitar duplicar los productos de ejemplo cuando se ejecuta nuevamente.

### 6.7. Ejecutar la aplicación

```powershell
python app.py
```

Abrir la siguiente dirección en el navegador:

[http://127.0.0.1:4000](http://127.0.0.1:4000)

Esta dirección corresponde al entorno local cuando la aplicación se ejecuta en el puerto 4000.

## 7. Equipo de desarrollo (Grupo Alegría)

- **Gabriel Arce:** Registro de productos, validaciones, alertas Flash y gestión de imágenes.
- **Mariel Saavedra:** Vista de detalle, edición de productos y confirmación de eliminación.
- **Dania Cano:** Búsqueda por nombre, filtros por categoría y rango de precios, script de datos de prueba y documentación.
- **Josué Trujillo Lozada:** Integración de funcionalidades de ajuste rápido de stock.
- **Yara Abigail Cadima Ortuño:** Integración de funcionalidades de exportación del inventario a CSV.

## 8. Repositorio y video demostrativo

- **Repositorio GitHub:** [https://github.com/marsaaavedra/GrupoAlegria-](https://github.com/marsaaavedra/GrupoAlegria-)
- **Video enlace de YouTube: **
