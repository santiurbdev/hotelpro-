import os
from dotenv import load_dotenv

load_dotenv()


def _parse_port(value: str | None, default: int = 3306) -> int:
    if value is None or not str(value).strip():
        return default
    try:
        return int(str(value).strip())
    except ValueError:
        return default


DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": _parse_port(os.getenv("DB_PORT"), 3306),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "hotelpro"),
}