import typing
import regex as re
import sys
from .helpers import *
from .handlers import *
from collections import deque

NAME_PREFIX = r"(?<![a-z_:])[a-z_]+:"
#RE_NEW_LINE = re.compile(r";(?![^[\]]*\])")
RE_NEW_LINE = re.compile(r";(?![^\[\]]*(?:\[[^\[\]]*\][^\[\]]*)*\])")
RE_LINE_MATCH = re.compile(
    rf"{NAME_PREFIX}(?(DEFINE)(?P<named_times_inner>(?:[^\[\]]+|\[(?&named_times_inner)\])*))(?P<number>int|N|[a-z_]+|(-?)\d+)\s*\*\s*\[(?P<named_times_group>(?&named_times_inner))\]"   #                                  g:N*[ ... ]
    r"|(?(DEFINE)(?P<times_inner>(?:[^\[\]]+|\[(?&times_inner)\])*))(?P<number2>int|N|[a-z_]+|(-?)\d+)\s*\*\s*\[(?P<times_group>(?&times_inner))\]"                                       #                                    N*[ ... ]
    rf"|{NAME_PREFIX}(?(DEFINE)(?P<named_inner>(?:[^\[\]]+|\[(?&named_inner)\])*))\[(?P<named_group>(?&named_inner))\]"                                                                   #                                    g:[ ... ]
    r"|(?(DEFINE)(?P<inner>(?:[^\[\]]+|\[(?&inner)\])*))(?<=\[)(?P<group>(?&inner))(?=\])"                                                                                                #                                      [ ... ]
    rf"|{NAME_PREFIX}(?P<named_extra>\?)(?![\w?])"                                                                                                                                        #                              e:?
    rf"|{NAME_PREFIX}(?P<named_type_greedy>str\*)(?![\w*])"                                                                                                                               #                     t:str*
    rf"|{NAME_PREFIX}(?P<named_type_len_list>(?:int|float|str)\[[1-9]\d*\])(?![\w\[])"                                                                                                    # n:int[5] f:float[7] t:str[1]
    rf"|{NAME_PREFIX}(?P<named_type_list>(?:int|str|float)\[\])(?![\w\[])"                                                                                                                # n:int[]  f:float[]  t:str[]
    rf"|{NAME_PREFIX}(?P<named_type>(?:int|str|float))\b"                                                                                                                                 # n:int    f:float    t:str
    r"|(?<!\w)(?P<discard>_)(?!\w)"                                                                                                                                                       #                                _
    r"|(?<![\w:])(?P<extra>\?)(?![\w?])"                                                                                                                                                  #                                ?
    r"|\b(?P<type_greedy>str\*)(?![\w*])"                                                                                                                                                 #                       str*
    r"|\b(?P<type_len_list>(?:int|float|str)\[[1-9]\d*\])(?![\w\[])"                                                                                                                      #   int[5]   float[7]   str[1]
    r"|\b(?P<type_list>(?:int|str|float)\[\])(?![\w\[])"                                                                                                                                  #   int[]    float[]    str[]
    r"|\b(?P<type>int|str|float)\b"                                                                                                                                                       #   int      float      str
)


def readline(stream: typing.TextIO) -> str:
    line = stream.readline()
    #if line == "": raise EOFError()
    return line.rstrip("\r\n")


def format_input(spec: str, stream: typing.TextIO | None = None, named_variables: bool = False, shrink_output_in_times_group: bool = False, _input_queue: deque[str] | None = None, _times: str | int | None = None, _single_line_do_not_clear_queue: bool = False, _saved_vars: dict[str, typing.Any] | None = None) -> list[typing.Any] | dict[str, typing.Any]:
    if stream is None: stream = sys.stdin

    output = {} if named_variables else []
    inp_queue: deque[str] = _input_queue if _input_queue is not None else deque()
    variables = _saved_vars if _saved_vars is not None else {}
    lines = RE_NEW_LINE.split(spec)

    if _times:
        if is_int(_times): num = int(_times)
        else:              num = handle_times(_times, inp_queue, lambda: readline(stream), variables)

        if num < 0: raise ValueError(f"Times number has to be greater or equal to zero, got {num}")

        t_out = []

        if _times == "int": t_out.append(num)
        for _ in range(num):
            ret = format_input(spec, stream, named_variables=named_variables, shrink_output_in_times_group=shrink_output_in_times_group, _input_queue=inp_queue, _single_line_do_not_clear_queue=True, _saved_vars=variables)
            # Instead of each iteration being in its own list if this flag is set allow them all to be in a single list if it only outputs a single element
            if shrink_output_in_times_group and len(ret) == 1:
                t_out.extend(ret)
            else:
                t_out.append(ret)

        return t_out

    for line in lines:
        if len(inp_queue) == 0: # Always 0 unless _input_queue is provided then only during the first run is it not 0
            inp = readline(stream)
            inps = inp.split(" ")
            inp_queue.extend(inps)

        for m in RE_LINE_MATCH.finditer(line):
            if m.lastgroup != "discard" and "named" not in m.lastgroup and named_variables: raise TypeError("Cannot add an unnamed value when named_variables=True")

            if "named" in m.lastgroup: var, dt = m.group().split(":", 1)
            else:                           dt = m.group()

            match (m.lastgroup):
                case "discard":             inp_queue.popleft(); continue
                case "named_times_group":   ret = format_input(m.group("named_times_group"), stream, named_variables=named_variables, shrink_output_in_times_group=shrink_output_in_times_group, _input_queue=inp_queue, _times=m.group("number"), _saved_vars=variables)
                case "times_group":         ret = format_input(m.group("times_group"), stream, named_variables=named_variables, shrink_output_in_times_group=shrink_output_in_times_group, _input_queue=inp_queue, _times=m.group("number2"), _saved_vars=variables)
                case "named_group":         ret = format_input(dt[1:-1], stream, named_variables=named_variables, _input_queue=inp_queue, _single_line_do_not_clear_queue=True, _saved_vars=variables) # Regex currently also includes the brackets in the match which are excess, so remove them here [1:-1] or fix the regex
                case "group":               ret = format_input(dt, stream, named_variables=named_variables, _input_queue=inp_queue, _single_line_do_not_clear_queue=True, _saved_vars=variables)
                case "named_extra":         ret = handle_extra(inp_queue)
                case "extra":               ret = handle_extra(inp_queue)
                case "named_type_greedy":   ret = handle_type_greedy(inp_queue)
                case "type_greedy":         ret = handle_type_greedy(inp_queue)
                case "named_type_len_list": ret = handle_type_list(dt, inp_queue, max_size=int(m.group().split("[", 1)[1][:-1]))
                case "type_len_list":       ret = handle_type_list(dt, inp_queue, max_size=int(m.group().split("[", 1)[1][:-1]))
                case "named_type_list":     ret = handle_type_list(dt, inp_queue, max_size=-1)
                case "type_list":           ret = handle_type_list(dt, inp_queue, max_size=-1)
                case "named_type":          ret = handle_type(dt, inp_queue)
                case "type":                ret = handle_type(dt, inp_queue)

            if "named" in m.lastgroup:
                variables[var] = ret
                ret = {var: ret}
            
            if isinstance(ret, dict) and not named_variables:
                output.extend([ v for v in ret.values() ])
            elif isinstance(ret, dict) and named_variables:
                output.update(ret)
            elif not isinstance(ret, dict) and not named_variables and "times" in m.lastgroup:
                output.extend(ret) # Unpack list to not nest lists when doing times group
            elif not isinstance(ret, dict) and not named_variables:
                output.append(ret)
            else:
                raise Exception("Unexpected error.")

        # If there is a single line in the spec and the flag is set do not clear the queue
        # Appped a ; to the end to manually clear the queue if you know there will be trailing data, otherwise do not
        if not (_single_line_do_not_clear_queue and len(lines) == 1) and line.strip() != "": inp_queue.clear()

    return output
