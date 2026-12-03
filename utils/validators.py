from datetime import datetime, date
import re


def validate_required(value) -> bool:
    """Valida que un valor exista y no quede vacío tras hacer strip."""
    if value is None:
        return False
    return bool(str(value).strip())


def validate_numeric(value, allow_float: bool = True, allow_negative: bool = False):
    """
    Convierte texto vacío a None (campo opcional) o a int/float.
    Retorna (ok, valor_o_None).
    """
    if value is None or not str(value).strip():
        return True, None

    text = str(value).strip()
    try:
        num = float(text) if (allow_float and "." in text) else int(text)
        if not allow_negative and num < 0:
            return False, None
        return True, num
    except ValueError:
        return False, None


def validate_int(value, allow_negative: bool = False, min_value: int | None = None):
    """
    Valida un entero opcional (vacío -> (True, None)).
    Útil para IDs (id_cliente, id_nivel_fidelizacion, id_hotel, etc.).
    """
    if value is None or not str(value).strip():
        return True, None

    text = str(value).strip()
    try:
        num = int(text)
        if not allow_negative and num < 0:
            return False, None
        if min_value is not None and num < min_value:
            return False, None
        return True, num
    except ValueError:
        return False, None


def validate_date(value, as_date: bool = True):
    """
    Convierte 'YYYY-MM-DD' a date (por defecto para columnas DATE de MySQL)
    o a datetime si as_date=False. Texto vacío -> (True, None).
    """
    if value is None or not str(value).strip():
        return True, None

    text = str(value).strip()
    try:
        dt = datetime.strptime(text, "%Y-%m-%d")
        return True, dt.date() if as_date else dt
    except ValueError:
        return False, None


def validate_time(value, required: bool = False):
    """
    Valida hora en formato 'HH:MM' o 'HH:MM:SS' (los segundos son opcionales).
    Retorna:
      - (True, 'HH:MM:SS') si es válida (normalizada a segundos para MySQL)
      - (True, None) si es opcional y viene vacía
      - (False, None) si es obligatoria y está vacía o tiene formato inválido
    """
    if value is None or not str(value).strip():
        return (False, None) if required else (True, None)

    text = str(value).strip()
    for fmt in ("%H:%M", "%H:%M:%S"):
        try:
            dt = datetime.strptime(text, fmt)
            return True, dt.strftime("%H:%M:%S")
        except ValueError:
            continue
    return False, None


def validate_datetime_parts(fecha_value, hora_value, required: bool = False):
    """
    Valida y combina fecha ('YYYY-MM-DD') y hora ('HH:MM' o 'HH:MM:SS') por separado.
    Retorna:
      - (True, 'YYYY-MM-DD HH:MM:SS') si ambos son válidos
      - (True, None) si es opcional y ambos quedan vacíos
      - (False, mensaje_error) si falta una parte cuando se pidió la otra o hay error
    """
    f_vacio = fecha_value is None or not str(fecha_value).strip()
    h_vacio = hora_value is None or not str(hora_value).strip()

    if f_vacio and h_vacio:
        if required:
            return False, "La fecha y la hora son obligatorias."
        return True, None

    if not f_vacio and h_vacio:
        return False, "Ingresaste la fecha pero falta la hora (formato HH:MM)."

    if f_vacio and not h_vacio:
        return False, "Ingresaste la hora pero falta la fecha (formato YYYY-MM-DD)."

    ok_fecha, fecha_obj = validate_date(fecha_value, as_date=True)
    if not ok_fecha or fecha_obj is None:
        return False, "Fecha inválida. Usa el formato YYYY-MM-DD (ej. 2026-12-03)."

    ok_hora, hora_str = validate_time(hora_value, required=True)
    if not ok_hora or hora_str is None:
        return False, "Hora inválida. Usa HH:MM (ej. 14:30) o HH:MM:SS."

    hora_obj = datetime.strptime(hora_str, "%H:%M:%S").time()
    dt_final = datetime.combine(fecha_obj, hora_obj)
    return True, dt_final.strftime("%Y-%m-%d %H:%M:%S")


def validate_email(value, required: bool = False):
    """
    Valida formato básico de correo electrónico.
    Si no es obligatorio y viene vacío, retorna (True, None).
    """
    if value is None or not str(value).strip():
        return (False, None) if required else (True, None)

    text = str(value).strip()
    patron = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    if re.match(patron, text):
        return True, text
    return False, None


def validate_dni(value, required: bool = False, min_len: int = 5, max_len: int = 20):
    """
    Valida un documento (DNI/pasaporte) alfanumérico sin espacios internos.
    Si no es obligatorio y viene vacío, retorna (True, None).
    """
    if value is None or not str(value).strip():
        return (False, None) if required else (True, None)

    text = str(value).strip().upper()
    if len(text) < min_len or len(text) > max_len:
        return False, None
    if not re.match(r"^[A-Z0-9-]+$", text):
        return False, None
    return True, text


def validate_phone(value, required: bool = False, min_len: int = 6, max_len: int = 20):
    """
    Valida un teléfono permitiendo dígitos, espacios, +, - y paréntesis.
    Si no es obligatorio y viene vacío, retorna (True, None).
    """
    if value is None or not str(value).strip():
        return (False, None) if required else (True, None)

    text = str(value).strip()
    digitos = re.sub(r"\D", "", text)
    if len(digitos) < min_len or len(text) > max_len:
        return False, None
    if not re.match(r"^[0-9+\-\s()]+$", text):
        return False, None
    return True, text


def validate_birth_date(value, required: bool = False):
    """
    Valida que fecha_nacimiento tenga formato YYYY-MM-DD y no sea futura.
    Retorna (True, date_o_None) o (False, None).
    """
    if value is None or not str(value).strip():
        return (False, None) if required else (True, None)

    ok, fecha = validate_date(value, as_date=True)
    if not ok or fecha is None:
        return False, None
    if fecha > date.today():
        return False, None
    return True, fecha