import re

import parse_source as ps


def replace_all(text):
    parts = text.split("`")
    for i in range(0, len(parts), 2):
        for repl, wth in ps.replace_table.items():
            parts[i] = parts[i].replace(repl, wth)

    return "`".join(parts)


ps.configure_parse(replace_all, "slate.pickle")
ps.run_parse()
# types that do not need explanation, ideally we don't want to expand this list too much
known_types = [
    "array",
    "table",
    "optional",
    "mixed",
    "int",
    "float",
    "double",
    "string",
    "function",
    "bool",
    "tuple",
    "variadic_args",
    "MAX_PLAYERS",
    "any",
    "IMAGE",
    # std library
    "map",
    "set",
    "vector",
    "span",
]
unknown_types = []


def check_types(ret):
    if not ret or ret == "nil":
        return

    parts = re.findall(
        r"(?:(?<=^)|(?<=,|<|\()|(?<=,\s))[a-zA-Z_][\w]+(?=$|[ ,<>])", ret
    )
    if not parts:
        if ret not in unknown_types and ret not in known_types:
            unknown_types.append(ret)
        return

    for part in parts:
        add_part = True
        for type in ps.types:
            if part == type["name"]:
                add_part = False
        for enum in ps.enums:
            if part == enum["name"]:
                add_part = False
        for alias in ps.aliases:
            if part == alias["name"]:
                add_part = False
        if add_part == True and not part in unknown_types and not part in known_types:
            unknown_types.append(part)


for lf in ps.funcs + ps.deprecated_funcs:
    if lf["name"].startswith("on_") or lf["name"] in ps.not_functions:
        continue
    if lf["comment"] and "NoDoc" in lf["comment"][0]:
        continue

    rpc_funcs = ps.rpcfunc(lf["cpp"])
    if rpc_funcs:
        for af in rpc_funcs:
            check_types(af["return"])
            check_types(af["param"])
        continue

    m = re.search(r"\(([^\{]*)\)\s*->\s*([^\{]*)", lf["cpp"])
    m2 = re.search(r"\(([^\{]*)\)", lf["cpp"])
    ret = ""
    param = ""
    if m:
        ret = m.group(2)
    if m or m2:
        param = (m or m2).group(1)

    if ret:
        for ret_type in ret.split("|"):
            check_types(ret_type.strip())
    if param:
        for param_type in param.split("|"):
            check_types(param_type.strip())

for type in ps.types:
    if "comment" in type and "NoDoc" in type["comment"]:
        continue
    type_name = type["name"]
    ctors = [] if type_name not in ps.constructors else ps.constructors[type_name]
    for var in ctors + type["vars"]:
        if "comment" in var and "NoDoc" in var["comment"]:
            continue
        if "signature" not in var:
            continue
        signature = var["signature"].strip()
        ret = ""
        param = ""
        if var["name"] == type_name:
            ret = type_name
        else:
            n = re.search(r"^\s*([^\( ]*)(\(([^\)]*))", signature)
            m = re.search(r"\s*([^\(]*)\s+([^\( ]*)(\(([^\)]*))?", signature)
            if n:
                if n.group(2):
                    param = n.group(2).strip("( ")
            elif m:
                ret = m.group(1)
                if m.group(3):
                    param = m.group(3).strip("( ")

        if param:
            for param_type in param.split("|"):
                check_types(param_type.strip())
        if ret:
            for ret_type in ret.split("|"):
                check_types(ret_type.strip())


if len(unknown_types) > 0:
    print("Found types not documented in the API")
    print(unknown_types)
    exit(1)
else:
    print("No Problems found")
