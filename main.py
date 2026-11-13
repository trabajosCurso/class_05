from dotenv import load_dotenv
from utils.DBType import DBType
from factory.DBAdapterFactory import Factory
from entities.cls_Autor import Autor
from entities.cls_Articulo import Articulo
from controllers.crtl_Autor import crtlAutor
from controllers.crtl_Articulo import crtlArticulo
import os

load_dotenv()

mysqlConfig = {
    'host':     os.environ.get('MYSQL_HOST'),
    'port':     os.environ.get('MYSQL_PORT', '3306'),
    'user':     os.environ.get('MYSQL_USER'),
    'password': os.environ.get('MYSQL_PASSWORD'),
    'database': os.environ.get('MYSQL_DATABASE')
}

mssqlConfig = {
    'host':     os.environ.get('MSSQL_HOST'),
    'port':     os.environ.get('MSSQL_PORT', '1433'),
    'user':     os.environ.get('MSSQL_USER'),
    'password': os.environ.get('MSSQL_PASSWORD'),
    'database': os.environ.get('MSSQL_DATABASE')
}

postgresConfig = {
    'host':     os.environ.get('POSTGRES_HOST'),
    'port':     os.environ.get('POSTGRES_PORT', '5432'),
    'user':     os.environ.get('POSTGRES_USER'),
    'password': os.environ.get('POSTGRES_PASSWORD'),
    'database': os.environ.get('POSTGRES_DATABASE')
}

mongoConfig = {
    'host':     os.environ.get('MONGO_HOST'),
    'port':     os.environ.get('MONGO_PORT', '27017'),
    'user':     os.environ.get('MONGO_USER'),
    'password': os.environ.get('MONGO_PASSWORD'),
    'database': os.environ.get('MONGO_DATABASE')
}

# ==================================================
print("=" * 50)
print("PRUEBAS DE AUTOR")
print("=" * 50)

try:
    autor = Autor(0, 'Merlina', 'Addams')
    crtlAutor(Factory(mysqlConfig).create(DBType.MySQL)).insert(autor)
except Exception as e:
    print('Insert autor MySQL ERROR:', e)
else:
    print('Insert autor MySQL: OK')

try:
    resu = crtlAutor(Factory(mysqlConfig).create(DBType.MySQL)).selectAll()
    for tupla in resu:
        if type(tupla) == dict:
            a = Autor(tupla['id_autor'], tupla['nombre'], tupla['apells'])
        else:
            a = Autor(tupla[0], tupla[1], tupla[2])
        print('  ID:', a.id_autor, ' Nombre:', a.nombre, a.apells)
except Exception as e:
    print('Select all autor MySQL ERROR:', e)
else:
    print('Select all autor MySQL: OK')

try:
    autor = Autor(1, 'Merlina', 'Addams V2')
    crtlAutor(Factory(mssqlConfig).create(DBType.MSSQL)).update(autor)
except Exception as e:
    print('Update autor MSSQL ERROR:', e)
else:
    print('Update autor MSSQL: OK')

try:
    buscar = Autor(1, '', '')
    resu = crtlAutor(Factory(postgresConfig).create(DBType.PostgreSQL)).selectOne(buscar)
    print('Select one autor PostgreSQL:', resu)
except Exception as e:
    print('Select one autor PostgreSQL ERROR:', e)
else:
    print('Select one autor PostgreSQL: OK')

# ==================================================
print()
print("=" * 50)
print("PRUEBAS DE ARTICULO")
print("=" * 50)

try:
    articulo = Articulo(0, 'Mi primer articulo', 'Contenido de prueba', 1)
    crtlArticulo(Factory(mysqlConfig).create(DBType.MySQL)).insert(articulo)
except Exception as e:
    print('Insert articulo MySQL ERROR:', e)
else:
    print('Insert articulo MySQL: OK')

try:
    resu = crtlArticulo(Factory(mssqlConfig).create(DBType.MSSQL)).selectAll()
    for tupla in resu:
        if type(tupla) == dict:
            art = Articulo(tupla['id_articulo'], tupla['titulo'], tupla['cuerpo'], tupla['id_autor'])
        else:
            art = Articulo(tupla[0], tupla[1], tupla[2], tupla[3])
        print('  ID:', art.id_articulo, ' Titulo:', art.titulo)
except Exception as e:
    print('Select all articulo MSSQL ERROR:', e)
else:
    print('Select all articulo MSSQL: OK')

try:
    articulo = Articulo(1, 'Titulo actualizado', 'Cuerpo actualizado', 1)
    crtlArticulo(Factory(postgresConfig).create(DBType.PostgreSQL)).update(articulo)
except Exception as e:
    print('Update articulo PostgreSQL ERROR:', e)
else:
    print('Update articulo PostgreSQL: OK')


print()
print("=" * 50)
print("PRUEBAS DE MONGODB")
print("=" * 50)

try:
    autor = Autor(0, 'Gomez', 'Addams')
    mongoAdapter = Factory(mongoConfig).create(DBType.MongoDB)
    crtlAutor(mongoAdapter).insertMongo(mongoAdapter, autor)
except Exception as e:
    print('Insert autor MongoDB ERROR:', e)
else:
    print('Insert autor MongoDB: OK')

try:
    mongoAdapter = Factory(mongoConfig).create(DBType.MongoDB)
    resu = crtlAutor(mongoAdapter).selectAllMongo(mongoAdapter)
    for doc in resu:
        print('  ID:', doc.get('_id'), ' Nombre:', doc.get('nombre'), doc.get('apells'))
except Exception as e:
    print('Select all autor MongoDB ERROR:', e)
else:
    print('Select all autor MongoDB: OK')
print("Fin de pruebas")
print("=" * 50)