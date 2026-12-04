from models.database import DatabaseConnector


class ClienteModel:

    def __init__(self, db: DatabaseConnector):
        self.db = db

    def get_all(self):
        return self.db.call_procedure("sp_GetAllClientes")

    def get_by_id(self, cliente_id: int):
        return self.db.call_procedure("sp_GetClienteById", (cliente_id,))

    def insert(
        self,
        nombre,
        apellido,
        dni,
        nacionalidad,
        fecha_nacimiento,
        direccion,
        telefono,
        correo_electronico,
        preferencias_especiales,
        id_nivel_fidelizacion,
    ):
        return self.db.call_procedure(
            "sp_InsertCliente",
            (
                nombre,
                apellido,
                dni,
                nacionalidad,
                fecha_nacimiento,
                direccion,
                telefono,
                correo_electronico,
                preferencias_especiales,
                id_nivel_fidelizacion,
            ),
        )

    def update(
        self,
        cliente_id: int,
        nombre,
        apellido,
        dni,
        nacionalidad,
        fecha_nacimiento,
        direccion,
        telefono,
        correo_electronico,
        preferencias_especiales,
        id_nivel_fidelizacion,
    ):
        return self.db.call_procedure(
            "sp_UpdateCliente",
            (
                cliente_id,
                nombre,
                apellido,
                dni,
                nacionalidad,
                fecha_nacimiento,
                direccion,
                telefono,
                correo_electronico,
                preferencias_especiales,
                id_nivel_fidelizacion,
            ),
        )

    def delete(self, cliente_id: int):
        return self.db.call_procedure("sp_DeleteCliente", (cliente_id,))