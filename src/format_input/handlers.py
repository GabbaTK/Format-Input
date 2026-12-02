import typing
from collections import deque
from .helpers import *

def handle_times(d: str, q: deque[str], read_stream: typing.Callable, var: dict[typing.Any]) -> int:
    match (d):
        case "int" | "N":
            ret = read_queue_or_stream(q, read_stream)
            if not is_int(ret): raise ValueError(f"Expected an integer, got {ret}")
            return int(ret)
        case _:
            try:
                val = var[d]
                if not is_int(val): raise ValueError(f"Expected an integer, got {val}")
                return int(val)
            except IndexError as exc:
                raise IndexError(f"No value found for variable '{d}'") from exc


def handle_extra(q: deque[str]) -> str:
    output = []

    while len(q) > 0:
        output.append(q.popleft())

    return " ".join(output)


def handle_type_greedy(q: deque[str]) -> str:
    output = []

    while len(q) > 0:
        inp = q.popleft()
        if is_str(inp):
            output.append(inp)
        else:
            q.appendleft(inp) # Not a string, return it back to the queue and return
            break

    return " ".join(output)

def handle_type_list(dt: str, q: deque[str], max_size = -1) -> list[str] | list[int] | list[float]:
    size_left = max_size
    output = []

    match (dt):
        case dt if dt.startswith("str"):
            while len(q) > 0 and size_left != 0:
                inp = q.popleft()
                if is_str(inp):
                    output.append(inp)
                    size_left -= 1
                else:
                    q.appendleft(inp) # Not a string, return it back to the queue and return
                    break

            return output
                
        case dt if dt.startswith("int"):
            while len(q) > 0 and size_left != 0:
                inp = q.popleft()
                if is_int(inp):
                    output.append(int(inp))
                    size_left -= 1
                else:
                    q.appendleft(inp) # Not an int, return it back to the queue and return
                    break

            return output

        case dt if dt.startswith("float"):
            while len(q) > 0 and size_left != 0:
                inp = q.popleft()
                if is_float(inp):
                    output.append(float(inp))
                    size_left -= 1
                else:
                    q.appendleft(inp) # Not a float, return it back to the queue and return
                    break

            return output

def handle_type(dt: str, q: deque[str]) -> str | int | float | None:
    inp = q.popleft()

    match (dt):
        case "str": return str(inp)
        case "int":
            not_empty(inp)
            try:
                return int(inp)
            except ValueError:
                return None
        case "float":
            not_empty(inp)
            try:
                if not is_float(inp): return None # Nan or inf check
                return float(inp)
            except ValueError:
                return None