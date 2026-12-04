CREATE DATABASE IF NOT EXISTS hotelpro;
USE hotelpro;

create table amenidad
(
    id_amenidad     int auto_increment
        primary key,
    nombre_amenidad varchar(100) not null
);

create table catering
(
    id_catering        int auto_increment
        primary key,
    nombre_catering    varchar(100)   not null,
    descripcion        text           null,
    precio_por_persona decimal(10, 2) not null,
    minimo_personas    int            null
);

create table checkin_checkout
(
    id_checkin_checkout     int auto_increment
        primary key,
    fecha_hora_llegada_real datetime       null,
    fecha_hora_salida_real  datetime       null,
    forma_pago              varchar(50)    not null,
    deposito_garantia       decimal(10, 2) null,
    observaciones           varchar(255)   null,
    id_reserva              int            not null,
    id_habitacion           int            not null,
    id_empleado             int            not null
);

create index id_empleado
    on checkin_checkout (id_empleado);

create index id_habitacion
    on checkin_checkout (id_habitacion);

create index id_reserva
    on checkin_checkout (id_reserva);

create definer = root@localhost trigger tr_actualizar_disponibilidad_habitacion
    after insert
    on checkin_checkout
    for each row
BEGIN

UPDATE habitacion
SET estado_actual = 'ocupada'
WHERE id_habitacion = NEW.id_habitacion;

END;

create definer = root@localhost trigger tr_acumular_puntos_cliente
    after update
    on checkin_checkout
    for each row
BEGIN

DECLARE v_id_cliente INT;

IF NEW.fecha_hora_salida_real IS NOT NULL AND OLD.fecha_hora_salida_real IS NULL THEN

SELECT id_cliente INTO v_id_cliente
FROM reserva WHERE id_reserva = NEW.id_reserva;

INSERT INTO puntos_cliente(id_cliente, puntos, fecha_actualizacion)
VALUES(v_id_cliente, 100, NOW());

END IF;

END;

create table cliente
(
    id_cliente              int auto_increment
        primary key,
    nombre                  varchar(100) not null,
    apellido                varchar(100) not null,
    DNI                     varchar(20)  not null,
    nacionalidad            varchar(50)  not null,
    fecha_nacimiento        date         not null,
    direccion               varchar(150) null,
    telefono                varchar(20)  not null,
    correo_electronico      varchar(100) not null,
    preferencias_especiales text         null,
    id_nivel_fidelizacion   int          not null,
    constraint DNI
        unique (DNI),
    constraint correo_electronico
        unique (correo_electronico)
);

create index id_nivel_fidelizacion
    on cliente (id_nivel_fidelizacion);

create table consumo_servicio
(
    id_consumo            int auto_increment
        primary key,
    fecha_hora_consumo    datetime       not null,
    cantidad              int            not null,
    precio_aplicado       decimal(10, 2) not null,
    observaciones         varchar(255)   null,
    id_cliente            int            not null,
    id_habitacion         int            not null,
    id_servicio_adicional int            not null,
    id_empleado           int            not null
);

create index id_cliente
    on consumo_servicio (id_cliente);

create index id_empleado
    on consumo_servicio (id_empleado);

create index id_habitacion
    on consumo_servicio (id_habitacion);

create index id_servicio_adicional
    on consumo_servicio (id_servicio_adicional);

create table empleado
(
    id_empleado        int auto_increment
        primary key,
    nombre             varchar(100) not null,
    apellido           varchar(100) not null,
    DNI                varchar(20)  not null,
    telefono           varchar(20)  not null,
    correo_electronico varchar(100) not null,
    cargo              varchar(50)  not null,
    fecha_contratacion date         not null,
    id_hotel           int          not null,
    constraint DNI
        unique (DNI),
    constraint correo_electronico
        unique (correo_electronico)
);

create index id_hotel
    on empleado (id_hotel);

create table equipamiento
(
    id_equipo     int auto_increment
        primary key,
    nombre_equipo varchar(100) not null
);

create table evento
(
    id_evento          int auto_increment
        primary key,
    tipo_evento        varchar(50)    not null,
    fecha_hora_inicio  datetime       not null,
    duracion           decimal(5, 2)  not null,
    numero_asistentes  int            not null,
    montaje_solicitado varchar(100)   null,
    precio_total       decimal(10, 2) not null,
    estado_evento      varchar(30)    not null,
    id_cliente         int            not null,
    id_salon           int            not null
);

create index id_cliente
    on evento (id_cliente);

create index id_salon
    on evento (id_salon);

create definer = root@localhost trigger tr_verificar_ocupacion_salones
    before insert
    on evento
    for each row
BEGIN

DECLARE v_ocupado INT;

SELECT COUNT(*) INTO v_ocupado
FROM evento
WHERE id_salon = NEW.id_salon
AND estado_evento IN ('confirmado', 'pendiente')
AND NEW.fecha_hora_inicio < DATE_ADD(fecha_hora_inicio, INTERVAL duracion*60 MINUTE)
AND DATE_ADD(NEW.fecha_hora_inicio, INTERVAL NEW.duracion*60 MINUTE) > fecha_hora_inicio;

IF v_ocupado > 0 THEN
SIGNAL SQLSTATE '45000'
SET MESSAGE_TEXT = 'Error: el salón ya está ocupado en esa fecha/hora';
END IF;

END;

create table evento_catering
(
    id_evento   int           not null,
    id_catering int           not null,
    cantidad    int default 1 not null,
    primary key (id_evento, id_catering)
);

create index id_catering
    on evento_catering (id_catering);

create table evento_equipamiento
(
    id_evento int           not null,
    id_equipo int           not null,
    cantidad  int default 1 not null,
    primary key (id_evento, id_equipo)
);

create index id_equipo
    on evento_equipamiento (id_equipo);

create table evt_llegadas_del_dia
(
    id_llegada       int auto_increment
        primary key,
    id_reserva       int          null,
    cliente          varchar(200) null,
    dni              varchar(20)  null,
    telefono         varchar(20)  null,
    fecha_llegada    date         null,
    numero_noches    int          null,
    estado_reserva   varchar(30)  null,
    fecha_generacion datetime     null
);

create table evt_notificaciones_reserva
(
    id_notificacion  int auto_increment
        primary key,
    id_reserva       int          null,
    mensaje          varchar(255) null,
    fecha_generacion datetime     null
);

create table evt_reporte_ocupacion
(
    id_reporte                 int auto_increment
        primary key,
    total_habitaciones         int           null,
    habitaciones_ocupadas      int           null,
    habitaciones_disponibles   int           null,
    habitaciones_mantenimiento int           null,
    porcentaje_ocupacion       decimal(5, 2) null,
    reservas_futuras           int           null,
    fecha_generacion           datetime      null
);

create table evt_reservas_liberadas
(
    id_liberacion     int auto_increment
        primary key,
    id_reserva        int            null,
    cliente           varchar(200)   null,
    fecha_llegada     date           null,
    deposito_recibido decimal(10, 2) null,
    estado_reserva    varchar(30)    null,
    motivo            varchar(100)   null,
    fecha_generacion  datetime       null
);

create table evt_tarifas_actualizadas
(
    id_registro         int auto_increment
        primary key,
    id_tarifa           int            null,
    nombre_temporada    varchar(30)    null,
    tarifa_base         decimal(10, 2) null,
    factor_temporada    decimal(4, 2)  null,
    tarifa_calculada    decimal(10, 2) null,
    fecha_actualizacion datetime       null
);

create table habitacion
(
    id_habitacion              int auto_increment
        primary key,
    numero_habitacion          varchar(10)    not null,
    piso                       int            not null,
    orientacion                varchar(30)    not null,
    estado_actual              varchar(30)    not null,
    caracteristicas_especiales varchar(255)   null,
    tarifa_base                decimal(10, 2) not null,
    id_hotel                   int            not null,
    id_tipo_habitacion         int            not null,
    constraint id_hotel
        unique (id_hotel, numero_habitacion)
);

create index id_tipo_habitacion
    on habitacion (id_tipo_habitacion);

create table hotel
(
    id_hotel                  int auto_increment
        primary key,
    nombre                    varchar(100) not null,
    categoria_estrellas       int          not null,
    direccion                 varchar(150) not null,
    telefono                  varchar(20)  not null,
    correo_electronico        varchar(100) not null,
    anio_inauguracion         int          not null,
    numero_total_habitaciones int          not null,
    hora_checkin              time         not null,
    hora_checkout             time         not null,
    id_gerente                int          null,
    constraint correo_electronico
        unique (correo_electronico)
);

create index fk_gerente_hotel
    on hotel (id_gerente);

create table hotel_servicio_general
(
    id_hotel            int not null,
    id_servicio_general int not null,
    primary key (id_hotel, id_servicio_general)
);

create index id_servicio_general
    on hotel_servicio_general (id_servicio_general);

create table nivel_fidelizacion
(
    id_nivel_fidelizacion int auto_increment
        primary key,
    nombre_nivel          varchar(30) not null,
    constraint nombre_nivel
        unique (nombre_nivel)
);

create table puntos_cliente
(
    id_punto            int auto_increment
        primary key,
    id_cliente          int      null,
    puntos              int      null,
    fecha_actualizacion datetime null
);

create table reserva
(
    id_reserva             int auto_increment
        primary key,
    fecha_creacion         datetime       not null,
    fecha_llegada          date           not null,
    fecha_salida           date           not null,
    numero_noches          int            not null,
    numero_adultos         int            not null,
    numero_ninos           int default 0  not null,
    deposito_recibido      decimal(10, 2) null,
    metodo_pago_deposito   varchar(50)    null,
    solicitudes_especiales varchar(255)   null,
    estado_reserva         varchar(30)    not null,
    id_cliente             int            not null,
    id_tipo_habitacion     int            not null,
    id_tarifa              int            not null
);

create index id_cliente
    on reserva (id_cliente);

create index id_tarifa
    on reserva (id_tarifa);

create index id_tipo_habitacion
    on reserva (id_tipo_habitacion);

create definer = root@localhost trigger tr_asignar_habitacion_optima
    before insert
    on reserva
    for each row
BEGIN

DECLARE v_preferencias VARCHAR(255);
DECLARE v_habitacion_sugerida VARCHAR(10);

SELECT preferencias_especiales INTO v_preferencias
FROM cliente
WHERE id_cliente = NEW.id_cliente;

IF v_preferencias IS NOT NULL THEN
SELECT numero_habitacion INTO v_habitacion_sugerida
FROM habitacion
WHERE id_tipo_habitacion = NEW.id_tipo_habitacion
AND estado_actual = 'disponible'
LIMIT 1;

IF v_habitacion_sugerida IS NOT NULL THEN
SET NEW.solicitudes_especiales = CONCAT(
COALESCE(NEW.solicitudes_especiales, ''),
'Sugerencia: Habitación ',
v_habitacion_sugerida,
' (preferencias: ',
v_preferencias,
')'
);
END IF;
END IF;

END;

create definer = root@localhost trigger tr_calcular_tarifa_temporada
    before insert
    on reserva
    for each row
BEGIN

IF NEW.id_tarifa IS NULL THEN
SET NEW.id_tarifa = (
SELECT t.id_tarifa
FROM tarifa t
INNER JOIN temporada temp ON t.id_temporada = temp.id_temporada
WHERE NEW.fecha_llegada BETWEEN temp.fecha_inicio AND temp.fecha_fin
LIMIT 1
);
END IF;

END;

create table reserva_habitacion
(
    id_reserva    int not null,
    id_habitacion int not null,
    primary key (id_reserva, id_habitacion)
);

create index id_habitacion
    on reserva_habitacion (id_habitacion);

create table salon
(
    id_salon           int auto_increment
        primary key,
    nombre_salon       varchar(100)  not null,
    ubicacion_en_hotel varchar(100)  not null,
    capacidad_maxima   int           not null,
    tamano_m2          decimal(6, 2) not null,
    id_hotel           int           not null
);

create index id_hotel
    on salon (id_hotel);

create table salon_configuracion
(
    id_configuracion        int auto_increment
        primary key,
    nombre_configuracion    varchar(50) not null,
    capacidad_configuracion int         not null,
    id_salon                int         not null
);

create index id_salon
    on salon_configuracion (id_salon);

create table salon_tarifa_duracion
(
    id_tarifa_salon int auto_increment
        primary key,
    duracion_horas  decimal(4, 2)  not null,
    tarifa          decimal(10, 2) not null,
    id_salon        int            not null
);

create index id_salon
    on salon_tarifa_duracion (id_salon);

create table servicio_adicional
(
    id_servicio_adicional  int auto_increment
        primary key,
    nombre_servicio        varchar(100)   not null,
    descripcion            text           null,
    horario_disponibilidad varchar(100)   null,
    precio                 decimal(10, 2) not null,
    duracion_tipica        varchar(30)    null,
    capacidad_maxima       int            null
);

create table servicio_general
(
    id_servicio_general     int auto_increment
        primary key,
    nombre_servicio_general varchar(100) not null
);

create table tarifa
(
    id_tarifa                    int auto_increment
        primary key,
    tarifa_base                  decimal(10, 2) not null,
    impuestos                    decimal(10, 2) not null,
    descuento_estadia_prolongada decimal(5, 2)  null,
    condiciones_especiales       varchar(255)   null,
    id_tipo_habitacion           int            not null,
    id_temporada                 int            not null
);

create index id_temporada
    on tarifa (id_temporada);

create index id_tipo_habitacion
    on tarifa (id_tipo_habitacion);

create table temporada
(
    id_temporada     int auto_increment
        primary key,
    nombre_temporada varchar(30)   not null,
    fecha_inicio     date          not null,
    fecha_fin        date          not null,
    factor_precio    decimal(4, 2) not null
);

create table tipo_habitacion
(
    id_tipo_habitacion         int auto_increment
        primary key,
    descripcion                varchar(255)  not null,
    capacidad_maxima_huespedes int           not null,
    tamano_m2                  decimal(6, 2) not null,
    numero_camas               int           not null,
    tipo_camas                 varchar(50)   not null
);

create table tipo_habitacion_amenidad
(
    id_tipo_habitacion int not null,
    id_amenidad        int not null,
    primary key (id_tipo_habitacion, id_amenidad)
);

create index id_amenidad
    on tipo_habitacion_amenidad (id_amenidad);

