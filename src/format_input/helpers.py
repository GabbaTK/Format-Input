import math
import typing
import regex as re
from collections import deque

def read_queue_or_stream(q: deque[str], read_stream: typing.Callable) -> str:
    if len(q) > 0: return q.popleft()
    return read_stream()

def not_empty(val: str):
    if val == "":
        raise EOFError("Tried to parse an empty string.")

def is_str(val: str) -> bool:
    return not (is_int(val) or is_float(val))

def is_int(val: str) -> bool:
    #try:
    #    int(val)
    #    return int(val) == float(val) # Returns false if val was actually a float, not a str
    #except ValueError:
    #    return False
    return bool(re.fullmatch(r"[+-]?\d+", str(val)))

def is_float(val: str) -> bool:
    try:
        num = float(val)
        if not math.isnan(num) and not math.isinf(num):
            return True
    except ValueError:
        return False
