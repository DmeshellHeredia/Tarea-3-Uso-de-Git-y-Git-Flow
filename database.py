import mysql.connector
from mysql.connector import Error

from config import Config


def obtener_conexion():
    return mysql.connector.connect(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE,
    )


def verificar_conexion():
    conexion = None
    cursor = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        return True, "Conexión con la base de datos exitosa."
    except Error:
        return False, (
            "No se pudo conectar a la base de datos. Verifica que MySQL "
            "esté disponible y que el archivo .env esté configurado correctamente."
        )
    finally:
        if cursor is not None:
            cursor.close()
        if conexion is not None and conexion.is_connected():
            conexion.close()
