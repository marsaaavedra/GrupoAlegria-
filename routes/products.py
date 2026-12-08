
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, make_response
from bson.objectid import ObjectId
import database as dbase
from models.product import Product, CATEGORIES
import os
from werkzeug.utils import secure_filename
import uuid
import csv
import io

products_bp = Blueprint('products', __name__)
db = dbase.dbConnection()

# A15: opciones de ordenamiento y tamaño de página
PER_PAGE = 10
SORT_OPTIONS = {
    'name_asc': ('Nombre: A-Z', 'name', 1),
    'name_desc': ('Nombre: Z-A', 'name', -1),
    'price_asc': ('Precio: menor a mayor', 'price', 1),
    'price_desc': ('Precio: mayor a menor', 'price', -1),
    'stock_asc': ('Stock: menor a mayor', 'stock', 1),
    'stock_desc': ('Stock: mayor a menor', 'stock', -1),
}
DEFAULT_SORT = 'name_asc'

# A17: Umbral para considerar un producto con stock bajo
LOW_STOCK_THRESHOLD = 5

# ==============================================================================
# SECCIÓN INTEGRANTE 1 (HU-04) & INTEGRANTE 4 (HU-10, HU-11): LISTAR Y FILTRAR
# ==============================================================================

@products_bp.route('/products', methods=['GET'])
def list_products():
    products_col = db['products']

 # Parámetros de búsqueda y filtros
    name = request.args.get('name', '').strip()
    category = request.args.get('category', '').strip()
    min_price = request.args.get('min_price', '').strip()
    max_price = request.args.get('max_price', '').strip()
    stock_status = request.args.get('stock_status', '').strip()

    query = {}

 # A10: Búsqueda por nombre
    if name:
        import re
        query['name'] = {
            '$regex': re.escape(name),
            '$options': 'i'
        }

 # A10: Filtro por categoría
    if category:
        if category in CATEGORIES:
            query['category'] = category
        else:
            category = ''

    # A17: Filtro por estado del stock
    if stock_status == 'agotado':
        query['stock'] = 0
    elif stock_status == 'bajo':
        query['stock'] = {
            '$gte': 1,
            '$lte': LOW_STOCK_THRESHOLD
        }
    else:
        stock_status = ''

    # A11: Filtro por rango de precios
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
            'stock_status': stock_status,
            'sort': sort,
        }.items() if v
    }

    first_page = max(1, page - 2)
    last_page = min(total_pages, page + 2)

    # A13: RESUMEN GENERAL DEL INVENTARIO
    inventory_summary = list(products_col.aggregate([
        {
            '$group': {
                '_id': None,

                # Cantidad total de productos
                'total_products': {
                    '$sum': 1
                },

                # Valor monetario total del inventario
                'total_stock_value': {
                    '$sum': {
                        '$multiply': [
                            {'$ifNull': ['$price', 0]},
                            {'$ifNull': ['$stock', 0]}
                        ]
                    }
                },

                # Productos con stock bajo: entre 1 y 5
                'low_stock': {
                    '$sum': {
                        '$cond': [
                            {
                                '$and': [
                                    {'$gt': [{'$ifNull': ['$stock', 0]}, 0]},
                                    {'$lte': [{'$ifNull': ['$stock', 0]}, LOW_STOCK_THRESHOLD]}
                                ]
                            },
                            1,
                            0
                        ]
                    }
                },

                # Productos agotados
                'out_of_stock': {
                    '$sum': {
                        '$cond': [
                            {'$eq': [{'$ifNull': ['$stock', 0]}, 0]},
                            1,
                            0
                        ]
                    }
                }
            }
        }
    ]))

    # Si no existen productos, inicializar las métricas en cero
    inventory_summary = inventory_summary[0] if inventory_summary else {
        'total_products': 0,
        'total_stock_value': 0,
        'low_stock': 0,
        'out_of_stock': 0
    }

    # A17: Utilizar el mismo contador global de productos agotados de A13
    out_of_stock_count = inventory_summary['out_of_stock']

    return render_template(
        'index.html',
        products=products_list,
        categories=CATEGORIES,
        name=name,
        category=category,
        min_price=min_price,
        max_price=max_price,

     
        # A15: Datos de ordenamiento y paginación
        sort=sort,
        sort_options=SORT_OPTIONS,
        page=page,
        total=total,
        total_pages=total_pages,
        page_numbers=range(first_page, last_page + 1),
        shown_from=(page - 1) * PER_PAGE + 1 if total else 0,
        shown_to=(page - 1) * PER_PAGE + len(products_list),
        active_filters=active_filters,

        # A13 y A17: Métricas y filtros de stock
        inventory_summary=inventory_summary,
        stock_status=stock_status,
        out_of_stock_count=out_of_stock_count,
        low_stock_threshold=LOW_STOCK_THRESHOLD
    )
 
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
        return render_template(
            'product_edit.html',
            product=product,
            categories=CATEGORIES
        )

    # POST: validar y actualizar
    form = {
        'name': request.form.get('name', '').strip(),
        'description': request.form.get('description', '').strip(),
        'price': request.form.get('price', '').strip(),
        'stock': request.form.get('stock', '').strip(),
        'category': request.form.get('category', '').strip()
    }

    image = request.files.get('image')
    image_url = request.form.get('image_url', '').strip()

    def back_to_form(message):
        """Vuelve al formulario conservando lo que el usuario escribió."""
        flash(message, 'warning')
        shown = dict(product)
        shown.update(form)
        return render_template(
            'product_edit.html',
            product=shown,
            categories=CATEGORIES
        )

    if not all(form.values()):
        return back_to_form('Todos los campos son obligatorios.')

    try:
        price = float(form['price'])
        stock = int(form['stock'])

        if price <= 0 or stock < 0:
            raise ValueError

    except ValueError:
        return back_to_form(
            'El precio debe ser mayor que 0 y el stock un entero no negativo.'
        )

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
            return back_to_form(
                'La URL de la imagen debe comenzar con http:// o https://'
            )

        new_image_path = image_url

    updated = {
        'name': form['name'],
        'description': form['description'],
        'price': price,
        'stock': stock,
        'category': form['category'],
        'image': new_image_path or product.get('image') or DEFAULT_IMAGE
    }

    try:
        db['products'].update_one(
            {'_id': product['_id']},
            {'$set': updated}
        )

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


# ---------------------------- A14: AJUSTE RÁPIDO DE STOCK ----------------------------
@products_bp.route('/products/<id>/stock/inc', methods=['POST'])
def stock_inc(id):
    """Aumenta en 1 el stock de un producto usando $inc en MongoDB."""
    if not ObjectId.is_valid(id):
        flash('ID de producto inválido.', 'danger')
        return redirect(url_for('products.list_products'))

    product = db['products'].find_one({'_id': ObjectId(id)})
    if product is None:
        flash('El producto solicitado no existe.', 'danger')
        return redirect(url_for('products.list_products'))

    name = product.get('name', 'el producto')

    try:
        db['products'].update_one(
            {'_id': ObjectId(id)},
            {'$inc': {'stock': 1}}
        )
        flash(f'Stock aumentado para "{name}".', 'success')
    except Exception as e:
        flash('Error al aumentar el stock: ' + str(e), 'danger')

    return redirect(url_for('products.list_products'))


@products_bp.route('/products/<id>/stock/dec', methods=['POST'])
def stock_dec(id):
    """Disminuye en 1 el stock de un producto usando $inc, sin permitir valores negativos."""
    if not ObjectId.is_valid(id):
        flash('ID de producto inválido.', 'danger')
        return redirect(url_for('products.list_products'))

    product = db['products'].find_one({'_id': ObjectId(id)})
    if product is None:
        flash('El producto solicitado no existe.', 'danger')
        return redirect(url_for('products.list_products'))

    name = product.get('name', 'el producto')

    current_stock = product.get('stock')
    try:
        current_stock = int(current_stock) if current_stock is not None else 0
    except (TypeError, ValueError):
        current_stock = 0

    if current_stock <= 0:
        flash(f'No se puede reducir el stock de "{name}" porque ya está en 0 (agotado).', 'warning')
        return redirect(url_for('products.list_products'))

    try:
        db['products'].update_one(
            {'_id': ObjectId(id)},
            {'$inc': {'stock': -1}}
        )
        flash(f'Stock reducido para "{name}".', 'success')
    except Exception as e:
        flash('Error al reducir el stock: ' + str(e), 'danger')

    return redirect(url_for('products.list_products'))

# A-14 exportacion de busqueda a csv
@products_bp.route('/products/export', methods=['GET'])
def export_products():
    products_col = db['products']

    name = request.args.get('name', '').strip()
    category = request.args.get('category', '').strip()
    min_price = request.args.get('min_price', '').strip()
    max_price = request.args.get('max_price', '').strip()
    stock_status = request.args.get('stock_status', '').strip()

    query = {}

    if name:
        import re
        query['name'] = {'$regex': re.escape(name), '$options': 'i'}

    if category in CATEGORIES:
        query['category'] = category

    if stock_status == 'agotado':
        query['stock'] = 0
    elif stock_status == 'bajo':
        query['stock'] = {
            '$gte': 1,
            '$lte': LOW_STOCK_THRESHOLD
        }

    price_filter = {}

    try:
        if min_price:
            price_filter['$gte'] = float(min_price)
        if max_price:
            price_filter['$lte'] = float(max_price)
        if any(value < 0 for value in price_filter.values()):
            raise ValueError

        if min_price and max_price and float(min_price) > float(max_price):
            price_filter = {}
            
    except ValueError:
        price_filter = {}

    if price_filter:
        query['price'] = price_filter

    products = products_col.find(query).sort('name', 1)

    output = io.StringIO()
    output.write('\ufeff')
    writer = csv.writer(output, delimiter=';')
    writer.writerow(['Producto', 'Descripción', 'Categoría', 'Precio (Bs)', 'Stock'])

    for product in products:
        writer.writerow([
            product.get('name', ''),
            product.get('description', ''),
            product.get('category', ''),
            product.get('price', 0),
            product.get('stock', 0),
        ])

    response = make_response(output.getvalue())
    response.headers['Content-Disposition'] = 'attachment; filename=productos.csv'
    response.headers['Content-Type'] = 'text/csv; charset=utf-8'
    return response