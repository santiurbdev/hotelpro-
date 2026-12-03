import mysql.connector
from mysql.connector import Error


class DatabaseConnector:

    def __init__(self, db_config: dict):
        # Si por accidente alguien pasa {"DB_CONFIG": {...}}, lo desenreda
        if isinstance(db_config, dict) and "DB_CONFIG" in db_config and isinstance(db_config["DB_CONFIG"], dict):
            db_config = db_config["DB_CONFIG"]

        self.config = {
            "host": db_config.get("host", "localhost"),
            "port": int(db_config.get("port", 3306)),
            "user": db_config.get("user", "root"),
            "password": db_config.get("password", ""),
            "database": db_config.get("database", "hotelpro"),
        }
        self.connection = None

    def connect(self):
        try:
            if self.connection is None or not self.connection.is_connected():
                self.connection = mysql.connector.connect(**self.config)
            return True, None
        except Error as err:
            mensaje = getattr(err, "msg", None) or str(err)
            return False, mensaje

    def disconnect(self):
        if self.connection is not None and self.connection.is_connected():
            self.connection.close()
            self.connection = None

    def call_procedure(self, proc_name: str, params: tuple = ()):
        cursor = None
        try:
            ok, err = self.connect()
            if not ok:
                return False, err

            cursor = self.connection.cursor()
            cursor.callproc(proc_name, params)

            rows = []
            for result in cursor.stored_results():
                rows.extend(result.fetchall())

            if self.connection.in_transaction:
                self.connection.commit()

            return True, rows
        except Error as err:
            try:
                if self.connection is not None and self.connection.in_transaction:
                    self.connection.rollback()
            except Error:
                pass
            mensaje = getattr(err, "msg", None) or str(err)
            return False, mensaje
        finally:
            if cursor is not None:
                cursor.close()