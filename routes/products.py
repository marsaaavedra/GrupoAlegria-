from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from bson.objectid import ObjectId
from pymongo import ReturnDocument
import database as dbase
from models.product import Product, CATEGORIES
import os
from werkzeug.utils import secure_filename
import uuid


products_bp = Blueprint('products', __name__)
db = dbase.dbConnection()

# A15: opciones de ordenamiento y tamaño de página
PER_PAGE = 10
SORT_OPTIONS = {
    'name_asc':   ('Nombre: A-Z', 'name', 1),
    'name_desc':  ('Nombre: Z-A', 'name', -1),
    'price_asc':  ('Precio: menor a mayor', 'price', 1),
    'price_desc': ('Precio: mayor a menor', 'price', -1),
    'stock_asc':  ('Stock: menor a mayor', 'stock', 1),
    'stock_desc': ('Stock: mayor a menor', 'stock', -1),
}
DEFAULT_SORT = 'name_asc'

# ==============================================================================
# SECCIÓN INTEGRANTE 1 (HU-04) & INTEGRANTE 4 (HU-10, HU-11): LISTAR Y FILTRAR
# ==============================================================================

@products_bp.route('/products', methods=['GET'])
def list_products():
    products_col = db['products']

    # Obtener parámetros de búsqueda
    name = request.args.get('name', '').strip()
    category = request.args.get('category', '').strip()
    min_price = request.args.get('min_price', '').strip()
    max_price = request.args.get('max_price', '').strip()

    query = {}

    # HU-10: Buscar por nombre
    if name:
        import re
        query['name'] = {
            '$regex': re.escape(name),
            '$options': 'i'
        }

    # HU-10: Filtrar por categoría
    if category:
        if category in CATEGORIES:
            query['category'] = category
        else:
            category = ''

    # HU-11: Filtrar por rango de precio
    price_filter = {}

    try:
        if min_price:
            price_filter['$gte'] = float(min_price)

        if max_price:
            price_filter['$lte'] = float(max_price)

        if any(value < 0 for value in price_filter.values()):
            raise ValueError

        if min_price and max_price and float(min_price) > float(max_price):
            flash('El precio mínimo no puede superar al máximo.', 'warning')
            price_filter = {}

    except ValueError:
        flash('Ingresa precios válidos y positivos.', 'warning')
        price_filter = {}

    if price_filter:
        query['price'] = price_filter

    # A15: ordenamiento (sort) y paginación (page)
    sort = request.args.get('sort', DEFAULT_SORT).strip()
    if sort not in SORT_OPTIONS:
        sort = DEFAULT_SORT
    _, sort_field, sort_direction = SORT_OPTIONS[sort]

    total = products_col.count_documents(query)
    total_pages = max(1, -(-total // PER_PAGE))  # división hacia arriba

    try:
        page = int(request.args.get('page', 1))
    except ValueError:
        page = 1
    page = min(max(page, 1), total_pages)

    # Consultar con filtros + orden + paginación.
    # '_id' como desempate para que el orden sea estable entre páginas.
    products_list = list(
        products_col.find(query)
        .sort([(sort_field, sort_direction), ('_id', 1)])
        .skip((page - 1) * PER_PAGE)
        .limit(PER_PAGE)
    )

    # Filtros activos: se conservan en los enlaces de paginación
    active_filters = {
        k: v for k, v in {
            'name': name,
            'category': category,
            'min_price': min_price,
            'max_price': max_price,
            'sort': sort,
        }.items() if v
    }

    first_page = max(1, page - 2)
    last_page = min(total_pages, page + 2)

    return render_template(
        'index.html',
        products=products_list,
        categories=CATEGORIES,
        name=name,
        category=category,
        min_price=min_price,
        max_price=max_price,
        sort=sort,
        sort_options=SORT_OPTIONS,
        page=page,
        total=total,
        total_pages=total_pages,
        page_numbers=range(first_page, last_page + 1),
        shown_from=(page - 1) * PER_PAGE + 1 if total else 0,
        shown_to=(page - 1) * PER_PAGE + len(products_list),
        active_filters=active_filters
    )


# ==============================================================================
# SECCIÓN INTEGRANTE 2 (HU-03, HU-05, HU-08): CREAR PRODUCTO E IMÁGENES
# ==============================================================================

@products_bp.route('/products/new', methods=['GET', 'POST'])
def create_product():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        description = request.form.get('description', '').strip()
        price = request.form.get('price', '').strip()
        stock = request.form.get('stock', '').strip()
        category = request.form.get('category', '').strip()
        image = request.files.get('image')
        image_url = request.form.get('image_url', '').strip()

        if not name or not description or not price or not stock or not category:
            flash('Todos los campos son obligatorios.', 'warning')
            return render_template('product_form.html', categories=CATEGORIES)

        try:
            price = float(price)
            stock = int(stock)

            if price <= 0 or stock < 0:
                raise ValueError

        except ValueError:
            flash('El precio y el stock deben ser números válidos y positivos.', 'warning')
            return render_template('product_form.html', categories=CATEGORIES)

        if category not in CATEGORIES:
            flash('Selecciona una categoría válida.', 'warning')
            return render_template('product_form.html', categories=CATEGORIES)

        image_path = '/static/img/default-product.png'

        if image and image.filename:
            allowed_extensions = {'png', 'jpg', 'jpeg', 'webp'}
            extension = image.filename.rsplit('.', 1)[-1].lower()

            if '.' not in image.filename or extension not in allowed_extensions:
                flash('La imagen debe ser PNG, JPG, JPEG o WEBP.', 'warning')
                return render_template('product_form.html', categories=CATEGORIES)

            filename = secure_filename(image.filename)
            filename = str(uuid.uuid4()) + '_' + filename

            upload_folder = current_app.config['UPLOAD_FOLDER']
            os.makedirs(upload_folder, exist_ok=True)
            image.save(os.path.join(upload_folder, filename))

            image_path = '/static/uploads/' + filename
        elif image_url:
            if not (image_url.startswith('http://') or image_url.startswith('https://')):
                flash('La URL de la imagen debe comenzar con http:// o https://', 'warning')
                return render_template('product_form.html', categories=CATEGORIES)
            image_path = image_url

        product = Product(name, description, price, stock, category, image_path)

        try:
            db['products'].insert_one(product.toDBCollection())
            flash('Producto registrado correctamente.', 'success')
            return redirect(url_for('products.list_products'))

        except Exception as e:
            flash('Error al guardar el producto: ' + str(e), 'danger')
            return render_template('product_form.html', categories=CATEGORIES)

    return render_template('product_form.html', categories=CATEGORIES)

# ==============================================================================
# SECCIÓN INTEGRANTE 3 (HU-06, HU-07, HU-09): DETALLE, EDICIÓN Y ELIMINACIÓN
# ==============================================================================

DEFAULT_IMAGE = '/static/img/default-product.png'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}


def _find_product(id):
    """Devuelve el producto con ese id, o None si el id es inválido o no existe."""
    if not ObjectId.is_valid(id):
        return None
    return db['products'].find_one({'_id': ObjectId(id)})


def _product_not_found():
    flash('El producto solicitado no existe.', 'danger')
    return redirect(url_for('products.list_products'))


def _is_uploaded_image(path):
    return bool(path) and path.startswith('/static/uploads/')


def _remove_uploaded_image(path):
    """Borra del disco una imagen subida (nunca la imagen por defecto)."""
    if not _is_uploaded_image(path):
        return
    filename = os.path.basename(path)
    full_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    if os.path.isfile(full_path):
        os.remove(full_path)


def _save_uploaded_image(image):
    """Guarda la imagen en static/uploads/ y devuelve su ruta web."""
    filename = str(uuid.uuid4()) + '_' + secure_filename(image.filename)
    upload_folder = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)
    image.save(os.path.join(upload_folder, filename))
    return '/static/uploads/' + filename


# ----------------------------- HU-06: DETALLE --------------------------------
@products_bp.route('/products/<id>', methods=['GET'])
def detail_product(id):
    product = _find_product(id)
    if product is None:
        return _product_not_found()
    return render_template('detail.html', product=product)


# ----------------------------- HU-07: EDITAR ---------------------------------
@products_bp.route('/products/<id>/edit', methods=['GET', 'POST'])
def edit_product(id):
    product = _find_product(id)
    if product is None:
        return _product_not_found()

    if request.method == 'GET':
        return render_template('product_edit.html', product=product,
                               categories=CATEGORIES)

    # POST: validar y actualizar
    form = {
        'name': request.form.get('name', '').strip(),
        'description': request.form.get('description', '').strip(),
        'price': request.form.get('price', '').strip(),
        'stock': request.form.get('stock', '').strip(),
        'category': request.form.get('category', '').strip(),
    }
    image = request.files.get('image')
    image_url = request.form.get('image_url', '').strip()

    def back_to_form(message):
        """Vuelve al formulario conservando lo que el usuario escribió."""
        flash(message, 'warning')
        shown = dict(product)
        shown.update(form)
        return render_template('product_edit.html', product=shown,
                               categories=CATEGORIES)

    if not all(form.values()):
        return back_to_form('Todos los campos son obligatorios.')

    try:
        price = float(form['price'])
        stock = int(form['stock'])
        if price <= 0 or stock < 0:
            raise ValueError
    except ValueError:
        return back_to_form('El precio debe ser mayor que 0 y el stock un entero no negativo.')

    if form['category'] not in CATEGORIES:
        return back_to_form('Selecciona una categoría válida.')

    new_image_path = None
    if image and image.filename:
        extension = image.filename.rsplit('.', 1)[-1].lower() if '.' in image.filename else ''
        if extension not in ALLOWED_EXTENSIONS:
            return back_to_form('La imagen debe ser PNG, JPG, JPEG o WEBP.')
        new_image_path = _save_uploaded_image(image)
    elif image_url:
        if not (image_url.startswith('http://') or image_url.startswith('https://')):
            return back_to_form('La URL de la imagen debe comenzar con http:// o https://')
        new_image_path = image_url

    updated = {
        'name': form['name'],
        'description': form['description'],
        'price': price,
        'stock': stock,
        'category': form['category'],
        'image': new_image_path or product.get('image') or DEFAULT_IMAGE,
    }

    try:
        db['products'].update_one({'_id': product['_id']}, {'$set': updated})
    except Exception as e:
        if new_image_path and _is_uploaded_image(new_image_path):
            _remove_uploaded_image(new_image_path)
        flash('Error al actualizar el producto: ' + str(e), 'danger')
        return redirect(url_for('products.edit_product', id=id))

    # Si se reemplazó la imagen, eliminar la anterior del disco si era local
    if new_image_path:
        _remove_uploaded_image(product.get('image'))

    flash('Producto actualizado correctamente.', 'success')
    return redirect(url_for('products.detail_product', id=id))


# ------------------------ HU-09: ELIMINAR (CONFIRMACIÓN) ---------------------
@products_bp.route('/products/<id>/delete', methods=['GET', 'POST'])
def delete_product(id):
    product = _find_product(id)
    if product is None:
        return _product_not_found()

    # GET: solo muestra la pantalla de confirmación, NO borra nada
    if request.method == 'GET':
        return render_template('delete_confirm.html', product=product)

    # POST: el usuario confirmó explícitamente
    try:
        db['products'].delete_one({'_id': product['_id']})
    except Exception as e:
        flash('Error al eliminar el producto: ' + str(e), 'danger')
        return redirect(url_for('products.detail_product', id=id))

    _remove_uploaded_image(product.get('image'))
    flash(f'El producto "{product["name"]}" fue eliminado.', 'success')
    return redirect(url_for('products.list_products'))


# ==============================================================================
# A14: AJUSTE RÁPIDO DE STOCK (+1 / -1)
# ==============================================================================

def _redirect_to_products():
    return redirect(url_for('products.list_products'))


def _adjust_stock(id, delta):
    """Ajusta el stock de forma atómica con $inc. delta = +1 o -1."""
    if not ObjectId.is_valid(id):
        flash('El producto solicitado no existe.', 'danger')
        return _redirect_to_products()

    oid = ObjectId(id)
    query = {'_id': oid}

    # El filtro impide que el stock baje de 0 incluso con peticiones simultáneas.
    if delta < 0:
        query['stock'] = {'$gt': 0}

    try:
        product = db['products'].find_one_and_update(
            query,
            {'$inc': {'stock': delta}},
            return_document=ReturnDocument.AFTER
        )
    except Exception as e:
        flash('Error al actualizar el stock: ' + str(e), 'danger')
        return _redirect_to_products()

    if product is not None:
        flash(
            f'Stock de "{product["name"]}" actualizado a {product["stock"]} unidades.',
            'success'
        )
        return _redirect_to_products()

    # No se actualizó: puede ser producto inexistente o stock ya en 0.
    existing = db['products'].find_one({'_id': oid}, {'name': 1})

    if existing is not None:
        flash(
            f'"{existing["name"]}" ya tiene 0 unidades; no se puede disminuir más.',
            'warning'
        )
    else:
        flash('El producto solicitado no existe.', 'danger')

    return _redirect_to_products()


@products_bp.route('/products/<id>/stock/inc', methods=['POST'])
def increase_stock(id):
    return _adjust_stock(id, 1)


@products_bp.route('/products/<id>/stock/dec', methods=['POST'])
def decrease_stock(id):
    return _adjust_stock(id, -1)