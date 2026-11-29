from collections import deque
from .helpers import *

def handle_named_type_greedy(dt: str, q: deque[str]) -> str:
    var, _ = dt.split(":")
    output = {var: []}

    while len(q) > 0:
        inp = q.popleft()
        if is_str(inp):
            output[var].append(inp)
        else:
            q.appendleft(inp) # Not a string, return it back to the queue and return
            break

    output[var] = " ".join(output[var])
    return output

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

def handle_named_type_list(dt: str, q: deque[str], max_size = -1) -> dict[str, list[str]] | dict[str, list[int]] | dict[str, list[float]]:
    size_left = max_size
    var, dt = dt.split(":")
    output = {var: []}

    match (dt):
        case dt if dt.startswith("str"):
            while len(q) > 0 and size_left != 0:
                inp = q.popleft()
                if is_str(inp):
                    output[var].append(inp)
                    size_left -= 1
                else:
                    q.appendleft(inp) # Not a string, return it back to the queue and return
                    break

            return output
                
        case dt if dt.startswith("int"):
            while len(q) > 0 and size_left != 0:
                inp = q.popleft()
                if is_int(inp):
                    output[var].append(int(inp))
                    size_left -= 1
                else:
                    q.appendleft(inp) # Not an int, return it back to the queue and return
                    break

            return output

        case dt if dt.startswith("float"):
            while len(q) > 0 and size_left != 0:
                inp = q.popleft()
                if is_float(inp):
                    output[var].append(float(inp))
                    size_left -= 1
                else:
                    q.appendleft(inp) # Not a float, return it back to the queue and return
                    break

            return output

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

def handle_named_type(dt: str, q: deque[str]) -> dict[str, str] | dict[str, int] | dict[str, float] | dict[str, None]:
    inp = q.popleft()
    var, dt = dt.split(":")

    match (dt):
        case "str": return {var: str(inp)}
        case "int":
            try:
                return {var: int(inp)}
            except ValueError:
                return {var: None}
        case "float":
            try:
                return {var: float(inp)}
            except ValueError:
                return {var: None}

def handle_type(dt: str, q: deque[str]) -> str | int | float | None:
    inp = q.popleft()

    match (dt):
        case "str": return str(inp)
        case "int":
            try:
                return int(inp)
            except ValueError:
                return None
        case "float":
            try:
                return float(inp)
            except ValueError:
                return None