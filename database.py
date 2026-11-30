import os
from pymongo import MongoClient
import certifi

DEFAULT_URI = 'mongodb+srv://alejandroreyes_db_user:2026Reyes..@cluster0.i9ajxat.mongodb.net/'
DB_NAME = 'supermercado_db'


def _load_env_file(path):
    """Carga variables de un archivo .env simple (CLAVE=valor)."""
    if not os.path.isfile(path):
        return
    with open(path, encoding='utf-8-sig') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            key, value = line.split('=', 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env_file(os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env'))

MONGO_URI = os.environ.get('MONGO_URI', DEFAULT_URI)


def dbConnection():
    try:
        options = {'serverSelectionTimeoutMS': 8000}

        if MONGO_URI.startswith('mongodb+srv') or 'tls=true' in MONGO_URI.lower():
            options['tlsCAFile'] = certifi.where()

        client = MongoClient(MONGO_URI, **options)
        return client[DB_NAME]
    except Exception as e:
        print('Error de conexión con la base de datos:', e)
        return None