from models.database import DatabaseConnector


class EmpleadoModel:

    def __init__(self, db: DatabaseConnector):
        self.db = db

    def get_all(self):
        return self.db.call_procedure("sp_GetAllEmpleados")

    def get_by_id(self, empleado_id: int):
        return self.db.call_procedure("sp_GetEmpleadoById", (empleado_id,))

    def insert(
        self,
        nombre,
        apellido,
        dni,
        telefono,
        correo_electronico,
        cargo,
        fecha_contratacion,
        id_hotel,
    ):
        return self.db.call_procedure(
            "sp_InsertEmpleado",
            (
                nombre,
                apellido,
                dni,
                telefono,
                correo_electronico,
                cargo,
                fecha_contratacion,
                id_hotel,
            ),
        )

    def update(
        self,
        empleado_id: int,
        nombre,
        apellido,
        dni,
        telefono,
        correo_electronico,
        cargo,
        fecha_contratacion,
        id_hotel,
    ):
        return self.db.call_procedure(
            "sp_UpdateEmpleado",
            (
                empleado_id,
                nombre,
                apellido,
                dni,
                telefono,
                correo_electronico,
                cargo,
                fecha_contratacion,
                id_hotel,
            ),
        )

    def delete(self, empleado_id: int):
        return self.db.call_procedure("sp_DeleteEmpleado", (empleado_id,))