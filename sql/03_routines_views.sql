create procedure sp_DeleteCheckinCheckout(IN p_id_checkin_checkout int)
BEGIN
    DELETE FROM checkin_checkout
    WHERE id_checkin_checkout = p_id_checkin_checkout;
END;

create procedure sp_DeleteCliente(IN p_id_cliente int)
BEGIN
    DECLARE v_count INT DEFAULT 0;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
        BEGIN
            ROLLBACK;
            RESIGNAL;
        END;

    START TRANSACTION;

    SELECT COUNT(*) INTO v_count
    FROM cliente
    WHERE id_cliente = p_id_cliente;
    IF v_count = 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El cliente no existe';
    END IF;

    -- No permitir eliminar si tiene reservas asociadas
    SELECT COUNT(*) INTO v_count
    FROM reserva
    WHERE id_cliente = p_id_cliente;
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'No se puede eliminar: el cliente tiene reservas asociadas';
    END IF;

    -- No permitir eliminar si tiene historial de puntos asociado
    SELECT COUNT(*) INTO v_count
    FROM puntos_cliente
    WHERE id_cliente = p_id_cliente;
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'No se puede eliminar: el cliente tiene registros de puntos asociados';
    END IF;

    DELETE FROM cliente
    WHERE id_cliente = p_id_cliente;

    COMMIT;

    SELECT 'Cliente eliminado correctamente' AS Message;
END;

create procedure sp_DeleteConsumoServicio(IN p_id_consumo int)
BEGIN
    DELETE FROM consumo_servicio
    WHERE id_consumo = p_id_consumo;
END;

create procedure sp_DeleteEmpleado(IN p_id_empleado int)
BEGIN
    DELETE FROM empleado
    WHERE id_empleado = p_id_empleado;
END;

create procedure sp_DeleteEvento(IN p_id_evento int)
BEGIN
    DELETE FROM evento
    WHERE id_evento = p_id_evento;
END;

create procedure sp_DeleteHabitacion(IN p_id_habitacion int)
BEGIN
    DELETE FROM habitacion
    WHERE id_habitacion = p_id_habitacion;
END;

create procedure sp_DeleteHotel(IN p_id_hotel int)
BEGIN
    DELETE FROM hotel
    WHERE id_hotel = p_id_hotel;
END;

create procedure sp_DeleteReserva(IN p_id_reserva int)
BEGIN
    DELETE FROM reserva
    WHERE id_reserva = p_id_reserva;
END;

create procedure sp_DeleteSalon(IN p_id_salon int)
BEGIN
    DELETE FROM salon
    WHERE id_salon = p_id_salon;
END;

create procedure sp_GetAllCheckinCheckout()
BEGIN
    SELECT cc.id_checkin_checkout,
           cc.fecha_hora_llegada_real,
           cc.fecha_hora_salida_real,
           cc.forma_pago,
           cc.deposito_garantia,
           cc.observaciones,
           cc.id_reserva,
           cc.id_habitacion,
           cc.id_empleado
    FROM checkin_checkout cc
    ORDER BY cc.id_checkin_checkout ASC;
END;

create procedure sp_GetAllClientes()
BEGIN
    SELECT c.id_cliente,
           c.nombre,
           c.apellido,
           c.DNI,
           c.nacionalidad,
           c.fecha_nacimiento,
           c.direccion,
           c.telefono,
           c.correo_electronico,
           c.preferencias_especiales,
           c.id_nivel_fidelizacion,
           nf.nombre_nivel AS nivel_fidelizacion
    FROM cliente c
             LEFT JOIN nivel_fidelizacion nf
                       ON c.id_nivel_fidelizacion = nf.id_nivel_fidelizacion
    ORDER BY c.id_cliente ASC;
END;

create procedure sp_GetAllConsumoServicio()
BEGIN
    SELECT cs.id_consumo,
           cs.fecha_hora_consumo,
           cs.cantidad,
           cs.precio_aplicado,
           cs.observaciones,
           cs.id_cliente,
           cs.id_habitacion,
           cs.id_servicio_adicional,
           cs.id_empleado
    FROM consumo_servicio cs
    ORDER BY cs.id_consumo ASC;
END;

create procedure sp_GetAllEmpleados()
BEGIN
    SELECT e.id_empleado,
           e.nombre,
           e.apellido,
           e.DNI,
           e.telefono,
           e.correo_electronico,
           e.cargo,
           e.fecha_contratacion,
           e.id_hotel
    FROM empleado e
    ORDER BY e.id_empleado ASC;
END;

create procedure sp_GetAllEventos()
BEGIN
    SELECT e.id_evento,
           e.tipo_evento,
           e.fecha_hora_inicio,
           e.duracion,
           e.numero_asistentes,
           e.montaje_solicitado,
           e.precio_total,
           e.estado_evento,
           e.id_cliente,
           e.id_salon
    FROM evento e
    ORDER BY e.id_evento ASC;
END;

create procedure sp_GetAllHabitaciones()
BEGIN
    SELECT h.id_habitacion,
           h.numero_habitacion,
           h.piso,
           h.orientacion,
           h.estado_actual,
           h.caracteristicas_especiales,
           h.tarifa_base,
           h.id_hotel,
           h.id_tipo_habitacion
    FROM habitacion h
    ORDER BY h.id_habitacion ASC;
END;

create procedure sp_GetAllHoteles()
BEGIN
    SELECT h.id_hotel,
           h.nombre,
           h.categoria_estrellas,
           h.direccion,
           h.telefono,
           h.correo_electronico,
           h.anio_inauguracion,
           h.numero_total_habitaciones,
           h.hora_checkin,
           h.hora_checkout,
           h.id_gerente
    FROM hotel h
    ORDER BY h.id_hotel ASC;
END;

create procedure sp_GetAllReservas()
BEGIN
    SELECT r.id_reserva,
           r.fecha_creacion,
           r.fecha_llegada,
           r.fecha_salida,
           r.numero_noches,
           r.numero_adultos,
           r.numero_ninos,
           r.deposito_recibido,
           r.metodo_pago_deposito,
           r.solicitudes_especiales,
           r.estado_reserva,
           r.id_cliente,
           r.id_tipo_habitacion,
           r.id_tarifa
    FROM reserva r
    ORDER BY r.id_reserva ASC;
END;

create procedure sp_GetAllSalones()
BEGIN
    SELECT s.id_salon,
           s.nombre_salon,
           s.ubicacion_en_hotel,
           s.capacidad_maxima,
           s.tamano_m2,
           s.id_hotel
    FROM salon s
    ORDER BY s.id_salon ASC;
END;

create procedure sp_GetCheckinCheckoutById(IN p_id_checkin_checkout int)
BEGIN
    SELECT cc.id_checkin_checkout,
           cc.fecha_hora_llegada_real,
           cc.fecha_hora_salida_real,
           cc.forma_pago,
           cc.deposito_garantia,
           cc.observaciones,
           cc.id_reserva,
           cc.id_habitacion,
           cc.id_empleado
    FROM checkin_checkout cc
    WHERE cc.id_checkin_checkout = p_id_checkin_checkout;
END;

create procedure sp_GetClienteById(IN p_id_cliente int)
BEGIN
    SELECT c.id_cliente,
           c.nombre,
           c.apellido,
           c.DNI,
           c.nacionalidad,
           c.fecha_nacimiento,
           c.direccion,
           c.telefono,
           c.correo_electronico,
           c.preferencias_especiales,
           c.id_nivel_fidelizacion,
           nf.nombre_nivel AS nivel_fidelizacion
    FROM cliente c
             LEFT JOIN nivel_fidelizacion nf
                       ON c.id_nivel_fidelizacion = nf.id_nivel_fidelizacion
    WHERE c.id_cliente = p_id_cliente;
END;

create procedure sp_GetConsumoServicioById(IN p_id_consumo int)
BEGIN
    SELECT cs.id_consumo,
           cs.fecha_hora_consumo,
           cs.cantidad,
           cs.precio_aplicado,
           cs.observaciones,
           cs.id_cliente,
           cs.id_habitacion,
           cs.id_servicio_adicional,
           cs.id_empleado
    FROM consumo_servicio cs
    WHERE cs.id_consumo = p_id_consumo;
END;

create procedure sp_GetEmpleadoById(IN p_id_empleado int)
BEGIN
    SELECT e.id_empleado,
           e.nombre,
           e.apellido,
           e.DNI,
           e.telefono,
           e.correo_electronico,
           e.cargo,
           e.fecha_contratacion,
           e.id_hotel
    FROM empleado e
    WHERE e.id_empleado = p_id_empleado;
END;

create procedure sp_GetEventoById(IN p_id_evento int)
BEGIN
    SELECT e.id_evento,
           e.tipo_evento,
           e.fecha_hora_inicio,
           e.duracion,
           e.numero_asistentes,
           e.montaje_solicitado,
           e.precio_total,
           e.estado_evento,
           e.id_cliente,
           e.id_salon
    FROM evento e
    WHERE e.id_evento = p_id_evento;
END;

create procedure sp_GetHabitacionById(IN p_id_habitacion int)
BEGIN
    SELECT h.id_habitacion,
           h.numero_habitacion,
           h.piso,
           h.orientacion,
           h.estado_actual,
           h.caracteristicas_especiales,
           h.tarifa_base,
           h.id_hotel,
           h.id_tipo_habitacion
    FROM habitacion h
    WHERE h.id_habitacion = p_id_habitacion;
END;

create procedure sp_GetHotelById(IN p_id_hotel int)
BEGIN
    SELECT h.id_hotel,
           h.nombre,
           h.categoria_estrellas,
           h.direccion,
           h.telefono,
           h.correo_electronico,
           h.anio_inauguracion,
           h.numero_total_habitaciones,
           h.hora_checkin,
           h.hora_checkout,
           h.id_gerente
    FROM hotel h
    WHERE h.id_hotel = p_id_hotel;
END;

create procedure sp_GetReservaById(IN p_id_reserva int)
BEGIN
    SELECT r.id_reserva,
           r.fecha_creacion,
           r.fecha_llegada,
           r.fecha_salida,
           r.numero_noches,
           r.numero_adultos,
           r.numero_ninos,
           r.deposito_recibido,
           r.metodo_pago_deposito,
           r.solicitudes_especiales,
           r.estado_reserva,
           r.id_cliente,
           r.id_tipo_habitacion,
           r.id_tarifa
    FROM reserva r
    WHERE r.id_reserva = p_id_reserva;
END;

create procedure sp_GetSalonById(IN p_id_salon int)
BEGIN
    SELECT s.id_salon,
           s.nombre_salon,
           s.ubicacion_en_hotel,
           s.capacidad_maxima,
           s.tamano_m2,
           s.id_hotel
    FROM salon s
    WHERE s.id_salon = p_id_salon;
END;

create procedure sp_InsertCheckinCheckout(IN p_fecha_hora_llegada_real datetime, IN p_fecha_hora_salida_real datetime,
                                          IN p_forma_pago varchar(50), IN p_deposito_garantia decimal(10, 2),
                                          IN p_observaciones varchar(255), IN p_id_reserva int, IN p_id_habitacion int,
                                          IN p_id_empleado int)
BEGIN
    INSERT INTO checkin_checkout (
        fecha_hora_llegada_real,
        fecha_hora_salida_real,
        forma_pago,
        deposito_garantia,
        observaciones,
        id_reserva,
        id_habitacion,
        id_empleado
    )
    VALUES (
               p_fecha_hora_llegada_real,
               p_fecha_hora_salida_real,
               p_forma_pago,
               p_deposito_garantia,
               p_observaciones,
               p_id_reserva,
               p_id_habitacion,
               p_id_empleado
           );
END;

create procedure sp_InsertCliente(IN p_nombre varchar(100), IN p_apellido varchar(100), IN p_DNI varchar(20),
                                  IN p_nacionalidad varchar(50), IN p_fecha_nacimiento date,
                                  IN p_direccion varchar(150), IN p_telefono varchar(20),
                                  IN p_correo_electronico varchar(100), IN p_preferencias_especiales text,
                                  IN p_id_nivel_fidelizacion int)
BEGIN
    DECLARE v_count INT DEFAULT 0;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
        BEGIN
            ROLLBACK;
            RESIGNAL;
        END;

    START TRANSACTION;

    SELECT COUNT(*) INTO v_count
    FROM cliente
    WHERE DNI = p_DNI;
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Ya existe un cliente registrado con ese DNI';
    END IF;

    SELECT COUNT(*) INTO v_count
    FROM cliente
    WHERE correo_electronico = p_correo_electronico;
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Ya existe un cliente registrado con ese correo electronico';
    END IF;

    IF p_id_nivel_fidelizacion IS NOT NULL THEN
        SELECT COUNT(*) INTO v_count
        FROM nivel_fidelizacion
        WHERE id_nivel_fidelizacion = p_id_nivel_fidelizacion;
        IF v_count = 0 THEN
            SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El nivel de fidelizacion indicado no existe';
        END IF;
    END IF;

    INSERT INTO cliente (
        nombre, apellido, DNI, nacionalidad, fecha_nacimiento,
        direccion, telefono, correo_electronico, preferencias_especiales,
        id_nivel_fidelizacion
    )
    VALUES (
               p_nombre, p_apellido, p_DNI, p_nacionalidad, p_fecha_nacimiento,
               p_direccion, p_telefono, p_correo_electronico, p_preferencias_especiales,
               p_id_nivel_fidelizacion
           );

    COMMIT;

    SELECT LAST_INSERT_ID() AS id_cliente, 'Cliente insertado correctamente' AS Message;
END;

create procedure sp_InsertConsumoServicio(IN p_fecha_hora_consumo datetime, IN p_cantidad int,
                                          IN p_precio_aplicado decimal(10, 2), IN p_observaciones varchar(255),
                                          IN p_id_cliente int, IN p_id_habitacion int, IN p_id_servicio_adicional int,
                                          IN p_id_empleado int)
BEGIN
    INSERT INTO consumo_servicio (
        fecha_hora_consumo,
        cantidad,
        precio_aplicado,
        observaciones,
        id_cliente,
        id_habitacion,
        id_servicio_adicional,
        id_empleado
    )
    VALUES (
               p_fecha_hora_consumo,
               p_cantidad,
               p_precio_aplicado,
               p_observaciones,
               p_id_cliente,
               p_id_habitacion,
               p_id_servicio_adicional,
               p_id_empleado
           );
END;

create procedure sp_InsertEmpleado(IN p_nombre varchar(100), IN p_apellido varchar(100), IN p_DNI varchar(20),
                                   IN p_telefono varchar(20), IN p_correo_electronico varchar(100),
                                   IN p_cargo varchar(50), IN p_fecha_contratacion date, IN p_id_hotel int)
BEGIN
    INSERT INTO empleado (
        nombre,
        apellido,
        DNI,
        telefono,
        correo_electronico,
        cargo,
        fecha_contratacion,
        id_hotel
    )
    VALUES (
               p_nombre,
               p_apellido,
               p_DNI,
               p_telefono,
               p_correo_electronico,
               p_cargo,
               p_fecha_contratacion,
               p_id_hotel
           );
END;

create procedure sp_InsertEvento(IN p_tipo_evento varchar(50), IN p_fecha_hora_inicio datetime,
                                 IN p_duracion decimal(5, 2), IN p_numero_asistentes int,
                                 IN p_montaje_solicitado varchar(100), IN p_precio_total decimal(10, 2),
                                 IN p_estado_evento varchar(30), IN p_id_cliente int, IN p_id_salon int)
BEGIN
    INSERT INTO evento (
        tipo_evento,
        fecha_hora_inicio,
        duracion,
        numero_asistentes,
        montaje_solicitado,
        precio_total,
        estado_evento,
        id_cliente,
        id_salon
    )
    VALUES (
               p_tipo_evento,
               p_fecha_hora_inicio,
               p_duracion,
               p_numero_asistentes,
               p_montaje_solicitado,
               p_precio_total,
               p_estado_evento,
               p_id_cliente,
               p_id_salon
           );
END;

create procedure sp_InsertHabitacion(IN p_numero_habitacion varchar(10), IN p_piso int, IN p_orientacion varchar(30),
                                     IN p_estado_actual varchar(30), IN p_caracteristicas_especiales varchar(255),
                                     IN p_tarifa_base decimal(10, 2), IN p_id_hotel int, IN p_id_tipo_habitacion int)
BEGIN
    INSERT INTO habitacion (
        numero_habitacion,
        piso,
        orientacion,
        estado_actual,
        caracteristicas_especiales,
        tarifa_base,
        id_hotel,
        id_tipo_habitacion
    )
    VALUES (
               p_numero_habitacion,
               p_piso,
               p_orientacion,
               p_estado_actual,
               p_caracteristicas_especiales,
               p_tarifa_base,
               p_id_hotel,
               p_id_tipo_habitacion
           );
END;

create procedure sp_InsertHotel(IN p_nombre varchar(100), IN p_categoria_estrellas int, IN p_direccion varchar(150),
                                IN p_telefono varchar(20), IN p_correo_electronico varchar(100),
                                IN p_anio_inauguracion int, IN p_numero_total_habitaciones int, IN p_hora_checkin time,
                                IN p_hora_checkout time, IN p_id_gerente int)
BEGIN
    INSERT INTO hotel (
        nombre,
        categoria_estrellas,
        direccion,
        telefono,
        correo_electronico,
        anio_inauguracion,
        numero_total_habitaciones,
        hora_checkin,
        hora_checkout,
        id_gerente
    )
    VALUES (
               p_nombre,
               p_categoria_estrellas,
               p_direccion,
               p_telefono,
               p_correo_electronico,
               p_anio_inauguracion,
               p_numero_total_habitaciones,
               p_hora_checkin,
               p_hora_checkout,
               p_id_gerente
           );
END;

create procedure sp_InsertReserva(IN p_fecha_creacion datetime, IN p_fecha_llegada date, IN p_fecha_salida date,
                                  IN p_numero_noches int, IN p_numero_adultos int, IN p_numero_ninos int,
                                  IN p_deposito_recibido decimal(10, 2), IN p_metodo_pago_deposito varchar(50),
                                  IN p_solicitudes_especiales varchar(255), IN p_estado_reserva varchar(30),
                                  IN p_id_cliente int, IN p_id_tipo_habitacion int, IN p_id_tarifa int)
BEGIN
    INSERT INTO reserva (
        fecha_creacion,
        fecha_llegada,
        fecha_salida,
        numero_noches,
        numero_adultos,
        numero_ninos,
        deposito_recibido,
        metodo_pago_deposito,
        solicitudes_especiales,
        estado_reserva,
        id_cliente,
        id_tipo_habitacion,
        id_tarifa
    )
    VALUES (
               p_fecha_creacion,
               p_fecha_llegada,
               p_fecha_salida,
               p_numero_noches,
               p_numero_adultos,
               p_numero_ninos,
               p_deposito_recibido,
               p_metodo_pago_deposito,
               p_solicitudes_especiales,
               p_estado_reserva,
               p_id_cliente,
               p_id_tipo_habitacion,
               p_id_tarifa
           );
END;

create procedure sp_InsertSalon(IN p_nombre_salon varchar(100), IN p_ubicacion_en_hotel varchar(100),
                                IN p_capacidad_maxima int, IN p_tamano_m2 decimal(6, 2), IN p_id_hotel int)
BEGIN
    INSERT INTO salon (
        nombre_salon,
        ubicacion_en_hotel,
        capacidad_maxima,
        tamano_m2,
        id_hotel
    )
    VALUES (
               p_nombre_salon,
               p_ubicacion_en_hotel,
               p_capacidad_maxima,
               p_tamano_m2,
               p_id_hotel
           );
END;

create procedure sp_UpdateCheckinCheckout(IN p_id_checkin_checkout int, IN p_fecha_hora_llegada_real datetime,
                                          IN p_fecha_hora_salida_real datetime, IN p_forma_pago varchar(50),
                                          IN p_deposito_garantia decimal(10, 2), IN p_observaciones varchar(255),
                                          IN p_id_reserva int, IN p_id_habitacion int, IN p_id_empleado int)
BEGIN
    UPDATE checkin_checkout
    SET fecha_hora_llegada_real = p_fecha_hora_llegada_real,
        fecha_hora_salida_real = p_fecha_hora_salida_real,
        forma_pago = p_forma_pago,
        deposito_garantia = p_deposito_garantia,
        observaciones = p_observaciones,
        id_reserva = p_id_reserva,
        id_habitacion = p_id_habitacion,
        id_empleado = p_id_empleado
    WHERE id_checkin_checkout = p_id_checkin_checkout;
END;

create procedure sp_UpdateCliente(IN p_id_cliente int, IN p_nombre varchar(100), IN p_apellido varchar(100),
                                  IN p_DNI varchar(20), IN p_nacionalidad varchar(50), IN p_fecha_nacimiento date,
                                  IN p_direccion varchar(150), IN p_telefono varchar(20),
                                  IN p_correo_electronico varchar(100), IN p_preferencias_especiales text,
                                  IN p_id_nivel_fidelizacion int)
BEGIN
    DECLARE v_count INT DEFAULT 0;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
        BEGIN
            ROLLBACK;
            RESIGNAL;
        END;

    START TRANSACTION;

    SELECT COUNT(*) INTO v_count
    FROM cliente
    WHERE id_cliente = p_id_cliente;
    IF v_count = 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El cliente no existe';
    END IF;

    SELECT COUNT(*) INTO v_count
    FROM cliente
    WHERE DNI = p_DNI AND id_cliente <> p_id_cliente;
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Otro cliente ya utiliza ese DNI';
    END IF;

    SELECT COUNT(*) INTO v_count
    FROM cliente
    WHERE correo_electronico = p_correo_electronico AND id_cliente <> p_id_cliente;
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Otro cliente ya utiliza ese correo electronico';
    END IF;

    IF p_id_nivel_fidelizacion IS NOT NULL THEN
        SELECT COUNT(*) INTO v_count
        FROM nivel_fidelizacion
        WHERE id_nivel_fidelizacion = p_id_nivel_fidelizacion;
        IF v_count = 0 THEN
            SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El nivel de fidelizacion indicado no existe';
        END IF;
    END IF;

    UPDATE cliente
    SET nombre = p_nombre,
        apellido = p_apellido,
        DNI = p_DNI,
        nacionalidad = p_nacionalidad,
        fecha_nacimiento = p_fecha_nacimiento,
        direccion = p_direccion,
        telefono = p_telefono,
        correo_electronico = p_correo_electronico,
        preferencias_especiales = p_preferencias_especiales,
        id_nivel_fidelizacion = p_id_nivel_fidelizacion
    WHERE id_cliente = p_id_cliente;

    COMMIT;

    SELECT 'Cliente actualizado correctamente' AS Message;
END;

create procedure sp_UpdateConsumoServicio(IN p_id_consumo int, IN p_fecha_hora_consumo datetime, IN p_cantidad int,
                                          IN p_precio_aplicado decimal(10, 2), IN p_observaciones varchar(255),
                                          IN p_id_cliente int, IN p_id_habitacion int, IN p_id_servicio_adicional int,
                                          IN p_id_empleado int)
BEGIN
    UPDATE consumo_servicio
    SET fecha_hora_consumo = p_fecha_hora_consumo,
        cantidad = p_cantidad,
        precio_aplicado = p_precio_aplicado,
        observaciones = p_observaciones,
        id_cliente = p_id_cliente,
        id_habitacion = p_id_habitacion,
        id_servicio_adicional = p_id_servicio_adicional,
        id_empleado = p_id_empleado
    WHERE id_consumo = p_id_consumo;
END;

create procedure sp_UpdateEmpleado(IN p_id_empleado int, IN p_nombre varchar(100), IN p_apellido varchar(100),
                                   IN p_DNI varchar(20), IN p_telefono varchar(20),
                                   IN p_correo_electronico varchar(100), IN p_cargo varchar(50),
                                   IN p_fecha_contratacion date, IN p_id_hotel int)
BEGIN
    UPDATE empleado
    SET nombre = p_nombre,
        apellido = p_apellido,
        DNI = p_DNI,
        telefono = p_telefono,
        correo_electronico = p_correo_electronico,
        cargo = p_cargo,
        fecha_contratacion = p_fecha_contratacion,
        id_hotel = p_id_hotel
    WHERE id_empleado = p_id_empleado;
END;

create procedure sp_UpdateEvento(IN p_id_evento int, IN p_tipo_evento varchar(50), IN p_fecha_hora_inicio datetime,
                                 IN p_duracion decimal(5, 2), IN p_numero_asistentes int,
                                 IN p_montaje_solicitado varchar(100), IN p_precio_total decimal(10, 2),
                                 IN p_estado_evento varchar(30), IN p_id_cliente int, IN p_id_salon int)
BEGIN
    UPDATE evento
    SET tipo_evento = p_tipo_evento,
        fecha_hora_inicio = p_fecha_hora_inicio,
        duracion = p_duracion,
        numero_asistentes = p_numero_asistentes,
        montaje_solicitado = p_montaje_solicitado,
        precio_total = p_precio_total,
        estado_evento = p_estado_evento,
        id_cliente = p_id_cliente,
        id_salon = p_id_salon
    WHERE id_evento = p_id_evento;
END;

create procedure sp_UpdateHabitacion(IN p_id_habitacion int, IN p_numero_habitacion varchar(10), IN p_piso int,
                                     IN p_orientacion varchar(30), IN p_estado_actual varchar(30),
                                     IN p_caracteristicas_especiales varchar(255), IN p_tarifa_base decimal(10, 2),
                                     IN p_id_hotel int, IN p_id_tipo_habitacion int)
BEGIN
    UPDATE habitacion
    SET numero_habitacion = p_numero_habitacion,
        piso = p_piso,
        orientacion = p_orientacion,
        estado_actual = p_estado_actual,
        caracteristicas_especiales = p_caracteristicas_especiales,
        tarifa_base = p_tarifa_base,
        id_hotel = p_id_hotel,
        id_tipo_habitacion = p_id_tipo_habitacion
    WHERE id_habitacion = p_id_habitacion;
END;

create procedure sp_UpdateHotel(IN p_id_hotel int, IN p_nombre varchar(100), IN p_categoria_estrellas int,
                                IN p_direccion varchar(150), IN p_telefono varchar(20),
                                IN p_correo_electronico varchar(100), IN p_anio_inauguracion int,
                                IN p_numero_total_habitaciones int, IN p_hora_checkin time, IN p_hora_checkout time,
                                IN p_id_gerente int)
BEGIN
    UPDATE hotel
    SET nombre = p_nombre,
        categoria_estrellas = p_categoria_estrellas,
        direccion = p_direccion,
        telefono = p_telefono,
        correo_electronico = p_correo_electronico,
        anio_inauguracion = p_anio_inauguracion,
        numero_total_habitaciones = p_numero_total_habitaciones,
        hora_checkin = p_hora_checkin,
        hora_checkout = p_hora_checkout,
        id_gerente = p_id_gerente
    WHERE id_hotel = p_id_hotel;
END;

create procedure sp_UpdateReserva(IN p_id_reserva int, IN p_fecha_creacion datetime, IN p_fecha_llegada date,
                                  IN p_fecha_salida date, IN p_numero_noches int, IN p_numero_adultos int,
                                  IN p_numero_ninos int, IN p_deposito_recibido decimal(10, 2),
                                  IN p_metodo_pago_deposito varchar(50), IN p_solicitudes_especiales varchar(255),
                                  IN p_estado_reserva varchar(30), IN p_id_cliente int, IN p_id_tipo_habitacion int,
                                  IN p_id_tarifa int)
BEGIN
    UPDATE reserva
    SET fecha_creacion = p_fecha_creacion,
        fecha_llegada = p_fecha_llegada,
        fecha_salida = p_fecha_salida,
        numero_noches = p_numero_noches,
        numero_adultos = p_numero_adultos,
        numero_ninos = p_numero_ninos,
        deposito_recibido = p_deposito_recibido,
        metodo_pago_deposito = p_metodo_pago_deposito,
        solicitudes_especiales = p_solicitudes_especiales,
        estado_reserva = p_estado_reserva,
        id_cliente = p_id_cliente,
        id_tipo_habitacion = p_id_tipo_habitacion,
        id_tarifa = p_id_tarifa
    WHERE id_reserva = p_id_reserva;
END;

create procedure sp_UpdateSalon(IN p_id_salon int, IN p_nombre_salon varchar(100), IN p_ubicacion_en_hotel varchar(100),
                                IN p_capacidad_maxima int, IN p_tamano_m2 decimal(6, 2), IN p_id_hotel int)
BEGIN
    UPDATE salon
    SET nombre_salon = p_nombre_salon,
        ubicacion_en_hotel = p_ubicacion_en_hotel,
        capacidad_maxima = p_capacidad_maxima,
        tamano_m2 = p_tamano_m2,
        id_hotel = p_id_hotel
    WHERE id_salon = p_id_salon;
END;

