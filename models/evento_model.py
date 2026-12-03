from models.database import DatabaseConnector


class EventoModel:

    def __init__(self, db: DatabaseConnector):
        self.db = db

    def get_all(self):
        return self.db.call_procedure("sp_GetAllEventos")

    def get_by_id(self, evento_id: int):
        return self.db.call_procedure("sp_GetEventoById", (evento_id,))

    def insert(
        self,
        tipo_evento,
        fecha_hora_inicio,
        duracion,
        numero_asistentes,
        montaje_solicitado,
        precio_total,
        estado_evento,
        id_cliente,
        id_salon,
    ):
        return self.db.call_procedure(
            "sp_InsertEvento",
            (
                tipo_evento,
                fecha_hora_inicio,
                duracion,
                numero_asistentes,
                montaje_solicitado,
                precio_total,
                estado_evento,
                id_cliente,
                id_salon,
            ),
        )

    def update(
        self,
        evento_id: int,
        tipo_evento,
        fecha_hora_inicio,
        duracion,
        numero_asistentes,
        montaje_solicitado,
        precio_total,
        estado_evento,
        id_cliente,
        id_salon,
    ):
        return self.db.call_procedure(
            "sp_UpdateEvento",
            (
                evento_id,
                tipo_evento,
                fecha_hora_inicio,
                duracion,
                numero_asistentes,
                montaje_solicitado,
                precio_total,
                estado_evento,
                id_cliente,
                id_salon,
            ),
        )

    def delete(self, evento_id: int):
        return self.db.call_procedure("sp_DeleteEvento", (evento_id,))