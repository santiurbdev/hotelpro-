from models.database import DatabaseConnector


class HotelModel:

    def __init__(self, db: DatabaseConnector):
        self.db = db

    def get_all(self):
        return self.db.call_procedure("sp_GetAllHoteles")

    def get_by_id(self, hotel_id: int):
        return self.db.call_procedure("sp_GetHotelById", (hotel_id,))

    def insert(
        self,
        nombre,
        categoria_estrellas,
        direccion,
        telefono,
        correo_electronico,
        anio_inauguracion,
        numero_total_habitaciones,
        hora_checkin,
        hora_checkout,
        id_gerente=None,
    ):
        return self.db.call_procedure(
            "sp_InsertHotel",
            (
                nombre,
                categoria_estrellas,
                direccion,
                telefono,
                correo_electronico,
                anio_inauguracion,
                numero_total_habitaciones,
                hora_checkin,
                hora_checkout,
                id_gerente,
            ),
        )

    def update(
        self,
        hotel_id: int,
        nombre,
        categoria_estrellas,
        direccion,
        telefono,
        correo_electronico,
        anio_inauguracion,
        numero_total_habitaciones,
        hora_checkin,
        hora_checkout,
        id_gerente=None,
    ):
        return self.db.call_procedure(
            "sp_UpdateHotel",
            (
                hotel_id,
                nombre,
                categoria_estrellas,
                direccion,
                telefono,
                correo_electronico,
                anio_inauguracion,
                numero_total_habitaciones,
                hora_checkin,
                hora_checkout,
                id_gerente,
            ),
        )

    def delete(self, hotel_id: int):
        return self.db.call_procedure("sp_DeleteHotel", (hotel_id,))