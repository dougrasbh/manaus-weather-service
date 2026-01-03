from datetime import datetime

def ensure_datetime(value):
    if isinstance(value, str):
        return datetime.strptime(value, "%Y-%m-%d")
    elif isinstance(value, datetime):
        return value
    else:
        raise TypeError(f"Tipo de dado inválido para datetime: {type(value)}")