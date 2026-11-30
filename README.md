# Sistema de Inventario de Supermercado

## 1. Descripción del proyecto

El proyecto consiste en el desarrollo de una aplicación web full-stack para la gestión de inventario de un supermercado. Permite administrar el catálogo de productos registrados, consultar sus fichas detalladas y realizar operaciones completas de mantenimiento (CRUD) con persistencia en la nube.

Además, facilita la búsqueda y organización de mercancía mediante filtros combinados por nombre, categoría de pasillo y rango de precios.

## 2. Objetivos

- Desarrollar una aplicación web modular con Flask para gestionar productos de un supermercado.
- Implementar operaciones completas de registro, consulta, edición y eliminación con confirmación.
- Gestionar imágenes de productos (carga local en `static/uploads/`, URL externa e imagen por defecto).
- Permitir la búsqueda dinámica de productos combinando nombre, categoría y rango de precios.
- Almacenar y consultar la información utilizando MongoDB Atlas.

## 3. Tecnologías utilizadas

- **Python 3:** lenguaje de programación principal.
- **Flask:** framework web con arquitectura modular mediante Blueprints.
- **MongoDB Atlas:** base de datos NoSQL en la nube.
- **PyMongo & Certifi:** driver de conexión segura TLS/SSL entre Python y MongoDB.
- **HTML5 & Jinja2:** motor de plantillas con herencia desde `base.html`.
- **Bootstrap 5.3 & Bootstrap Icons:** diseño responsivo de la interfaz.
- **Git & GitHub:** control de versiones y trabajo colaborativo.

## 4. Estructura del proyecto

```text
GrupoAlegria-/
│
├── app.py                      # Punto de entrada principal y registro de Blueprints
├── database.py                 # Configuración y conexión a MongoDB Atlas
├── seed_products.py            # Script de carga inicial de 15 productos de prueba
├── requirements.txt            # Dependencias del proyecto
├── README.md                   # Documentación técnica
│
├── models/
│   └── product.py              # Modelo Product y categorías oficiales del supermercado
│
├── routes/
│   └── products.py             # Rutas CRUD, validaciones, manejo de archivos y filtros
│
├── static/
│   ├── img/
│   │   └── default-product.png # Imagen genérica por defecto
│   └── uploads/                # Carpeta de almacenamiento de imágenes subidas
│
└── templates/
    ├── base.html               # Plantilla maestra (Navbar y alertas Flash)
    ├── index.html              # Listado principal y panel de búsqueda/filtros
    ├── product_form.html       # Formulario de registro de nuevo producto
    ├── detail.html             # Ficha de detalle individual del producto
    ├── product_edit.html       # Formulario de edición de producto
    └── delete_confirm.html     # Pantalla de confirmación de eliminación
```

## 5. Funcionalidades del sistema

- **Listado de Inventario (`/products`):** Visualización tabular responsiva con estado de stock, precio y accesos directos a las acciones CRUD.
- **Registro de Productos (`/products/new`):** Formulario con validación de datos numéricos, selección de categoría y asignación de imagen mediante carga local (`PNG`, `JPG`, `JPEG`, `WEBP`), URL externa o imagen por defecto.
- **Detalle de Producto (`/products/<id>`):** Ficha completa con imagen ampliada, descripción e indicador visual de disponibilidad.
- **Edición de Producto (`/products/<id>/edit`):** Precarga de datos existentes, actualización en MongoDB y reemplazo limpio de archivos de imagen o URL.
- **Eliminación Segura (`/products/<id>/delete`):** Pantalla intermedia de confirmación antes de borrar el documento y su archivo local asociado.
- **Búsqueda y Filtros Combinados:** Consulta dinámica en MongoDB utilizando expresiones regulares insensibles a mayúsculas (`$regex`) y operadores de rango (`$gte`, `$lte`).

## 6. Instalación y ejecución

### Requisitos previos

- Python 3.10 o superior instalado.
- Acceso a internet (para conexión con MongoDB Atlas).
- Git instalado.

### Clonar el repositorio

```bash
git clone [https://github.com/marsaaavedra/GrupoAlegria-.git](https://github.com/marsaaavedra/GrupoAlegria-.git)
cd GrupoAlegria-
```

### Crear y activar el entorno virtual

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Instalar las dependencias

```bash
pip install -r requirements.txt
```

### Poblar datos de prueba (Opcional)

Para cargar los 15 productos iniciales de supermercado en la base de datos:

```bash
python seed_products.py
```

### Ejecutar la aplicación

```bash
python app.py
```

Abrir en el navegador:

```text
[http://127.0.0.1:4000](http://127.0.0.1:4000)
```

## 7. Equipo de desarrollo (Grupo Alegría)

- **Integrante 1:** Alejandro Reyes — Arquitectura modular, conexión MongoDB Atlas, modelo `Product`, plantilla base y vista de inventario.
- **Integrante 2:** Gabriel Arce — Registro de productos, validaciones, alertas Flash y gestión de imágenes.
- **Integrante 3:** Mariel Saavedra — Vista de detalle, edición de productos y pantalla de confirmación de borrado.
- **Integrante 4:** Dania Cano — Buscador por nombre, filtros combinados por categoría y rango de precios, script de datos de prueba y documentación.

## 8. Repositorio y Video Demostrativo

- **Repositorio GitHub:** https://github.com/marsaaavedra/GrupoAlegria-
- **Video Demostrativo (máx. 3 min):** *[Pegar aquí el enlace de YouTube / Google Drive antes de entregar]*
