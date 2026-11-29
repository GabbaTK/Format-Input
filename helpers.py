import math

def is_str(val: str) -> bool:
    return not (is_int(val) or is_float(val))

def is_int(val: str) -> bool:
    try:
        int(val)
        return True
    except ValueError:
        return False

def is_float(val: str) -> bool:
    try:
        num = float(val)
        if not math.isnan(num) and not math.isinf(num):
            return True
    except ValueError:
        return False
