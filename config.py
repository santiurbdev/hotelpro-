"""
config.py
─────────
Configuración de conexión a MySQL — misma BD que 03_GUI_DB (Northwindx),
creada por 03_GUI_DB/northwind_stored_procedures.sql.
"""
DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "",          # pon aquí tu contraseña de MySQL
    "database": "hotelpro",  # pon aquí el nombre exacto de tu base de datos
}