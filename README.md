# Sistema de Inventario de Supermercado

## 1. Descripción del proyecto

El proyecto consiste en el desarrollo de una aplicación web para la gestión del inventario de un supermercado. Permite administrar los productos registrados, consultar sus fichas detalladas y realizar operaciones de creación, consulta, edición y eliminación (CRUD), almacenando la información en MongoDB Atlas.

Además, facilita la búsqueda y organización de productos mediante filtros combinados por nombre, categoría y rango de precios.

## 2. Objetivos

- Desarrollar una aplicación web modular utilizando Flask para gestionar productos de un supermercado.
- Implementar operaciones de registro, consulta, edición y eliminación de productos.
- Gestionar imágenes mediante carga local, URL externa o imagen predeterminada.
- Permitir la búsqueda de productos por nombre y la aplicación de filtros por categoría y rango de precios.
- Almacenar y consultar la información utilizando MongoDB Atlas.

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
│   └── products.py             # Rutas, operaciones CRUD y filtros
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

### Búsqueda y filtros

- Búsqueda de productos por nombre.
- Filtrado por categoría.
- Filtrado mediante precio mínimo y máximo.
- Combinación de diferentes criterios de búsqueda.
- Opción para limpiar los filtros aplicados.

## 6. Instalación y ejecución

### Requisitos previos

- Python 3.10 o superior.
- Git instalado.
- Acceso a internet.
- Una base de datos configurada en MongoDB Atlas.

### 6.1. Clonar el repositorio

```bash
git clone https://github.com/marsaaavedra/GrupoAlegria-.git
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

Antes de ejecutar el sistema, se debe configurar la URI de conexión en `database.py`, utilizando las credenciales del usuario de base de datos y el clúster correspondiente.

La base de datos utilizada por el proyecto es:

```text
supermercado_db
```

No se deben publicar contraseñas ni credenciales reales en el repositorio.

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

- **Integrante 1: Alejandro Reyes** — Arquitectura modular, conexión con MongoDB Atlas, modelo `Product`, plantilla base y vista de inventario.
- **Integrante 2: Gabriel Arce** — Registro de productos, validaciones, alertas Flash y gestión de imágenes.
- **Integrante 3: Mariel Saavedra** — Vista de detalle, edición de productos y confirmación de eliminación.
- **Integrante 4: Dania Cano** — Búsqueda por nombre, filtros por categoría y rango de precios, script de datos de prueba y documentación.

## 8. Repositorio y video demostrativo

- **Repositorio GitHub:** https://github.com/marsaaavedra/GrupoAlegria-
- **Video demostrativo (máximo 3 minutos): https://drive.google.com/file/d/1Nvtgvmo0d9HchbLXYwFwn892V3BVsk6T/view?usp=drive_link