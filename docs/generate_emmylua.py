#from bdb import Breakpoint
import re
#from generate_util import print_console

import generate_util as gu
import parse_source as ps

replace_table = {
    "uint8_t": "integer",
    "uint16_t": "integer",
    "uint32_t": "integer",
    "uint64_t": "integer",
    "int8_t": "integer",
    "int16_t": "integer",
    "int32_t": "integer",
    "int64_t": "integer",
    "ssize_t": "integer",
    "size_t": "integer",
    "in_port_t": "integer",
    "ImU32": "integer",
    "vector": "Array",
    "array": "Array",
    "unordered_map": "table",
    ", identity_hasher<>": "",
    "char*": "string",
    "wstring": "string",
    "u16string": "string",
    "char16_t*": "string",
    "string_view": "string",
    "std::pair": "tuple",
    "FMODStudio::": "FMOD",
    "FMODLoadBankFlags": "FMOD_LOAD_BANK_FLAGS",
    "FMODLoadingState": "FMOD_LOADING_STATE",
    "FMODStopMode": "FMOD_STOP_MODE",
    "FMODPlaybackState": "FMOD_PLAYBACK_STATE",
    "FMODParameterType": "FMOD_PARAMETER_TYPE",
    "FMODParameterFlags": "FMOD_PARAMETER_FLAGS",
    "std::": "",
    "sol::": "",
    "unsigned": "",
    " = nullopt": "",
    "void": "",
    "constexpr": "",
    "inline ": "",
    "shared_ptr": "",
    "[[nodiscard]]": "",
    "[[maybe_unused]]": "",
    "self_return<&": "",
    ">()": "",
    "...va:": "...ent_type:",
    "set<": "Array<",
    "span<": "Array<",

    "game_table": "table",
    "custom_table": "table",
    "game_Array": "Array",
    "custom_Array": "Array",

    "const ": "",
    "EmittedParticlesInfo": "Array<Particle>",
    "object": "any",
    "ImVec2": "Vec2",
    "BucketItem": "any",
    "ENTITY_MASK": "MASK",
}

reFloat = re.compile(r"\bfloat\b")
reInt = re.compile(r"\bint\b")
reOptional = re.compile(r"optional<(.+?)>")
reBool = re.compile(r"bool\b")
reMap = re.compile(r"\bmap<")
reArr = re.compile(r"(\bArray<(?:(\w+<.+>)|(\w+(?:<.+>)?))(?:, )? ?(.*)>)")


def replace_all(text):
    text = reFloat.sub("number", text)
    text = reInt.sub("integer", text)
    text = reBool.sub("boolean", text)
    text = reOptional.sub(r"\1?", text)
    text = reMap.sub("table<", text)
    if "Array<" in text:
        newText = text
        dimension = 1
        while True:
            m = reArr.search(newText)
            if m:
                if m[2]:
                    dimension += 1
                    newText = m[2]
                elif m[3]:
                    newText = f"{m[3]}" + ("[]" * dimension)
                    text = reArr.sub(newText, text)
                    break
            else:
                break


    parts = text.split("`")
    for i in range(0, len(parts), 2):
        for repl, wth in replace_table.items():
            parts[i] = parts[i].replace(repl, wth)

    return "`".join(parts)


ps.configure_parse(replace_all, "emmy_lua.pickle")
ps.run_parse()


reRemoveDefault = re.compile(r" = .*")


def split_params(params_text):
    """Yields (type, name, optional) per parameter."""
    params = []
    for position, param in enumerate(ps.custom_split(params_text), 1):
        stripped = reRemoveDefault.sub("", param)
        optional = stripped != param
        param = stripped.strip()
        if not param:
            continue
        p_type, separator, p_name = param.rpartition(" ")
        if not separator:
            p_type, p_name = param, f"param{position}"
        p_type = replace_all(p_type.strip())
        params.append((p_type, p_name.strip(), optional and not p_type.endswith("?")))
    return params


def get_emmylua_signature(cb_signature):
    params = cpp_params_to_emmy_lua_fun(cb_signature["param"])
    ret = replace_all(cb_signature["return"])
    return f"fun({params}): {ret}"


def cpp_params_to_emmy_lua(params_text, cb_signatures=None):
    return_typed = ""
    return_normal = ""
    for p_type, p_name, optional in split_params(params_text):
        if p_type == "variadic_args":
            return_typed += f"\n---@vararg any"
            return_normal += f"..."
        else:
            if cb_signatures and p_type == "function":
                if len(cb_signatures) == 1:
                    cb_signature = next(iter(cb_signatures.values()))
                    p_type = get_emmylua_signature(cb_signature)
                elif p_name in cb_signatures:
                    p_type = get_emmylua_signature(cb_signatures[p_name])
            return_typed += f"\n---@param {p_name}{'?' if optional else ''} {p_type}"
            return_normal += p_name
        return_normal += ", "
    return_normal = return_normal[0:-2]
    return return_typed, return_normal


def cpp_params_to_emmy_lua_fun(params_text):
    return ", ".join(
        f"{p_name}{'?' if optional else ''}: {p_type}"
        for p_type, p_name, optional in split_params(params_text)
    )


reTuple = re.compile(r"tuple<(.*?)>")


def fix_return(ret):
    ret = replace_all(ret)
    tuple_contents = reTuple.match(ret)
    if tuple_contents:
        ret = f"{tuple_contents.group(1)}"
    else:
        ret = f"{ret}"
    return ret


def print_func(name, params, ret, typed_params):
    ret = fix_return(ret)
    fun = f"{typed_params}\n---@return {ret}\nfunction {name}({params}) end".strip()
    print(fun)


reMarkdownLink = re.compile(r"(\[\w+\])\((#\w+?)\)")


def print_comment(lf):
    if lf["comment"]:
        for com in lf["comment"]:
            com = com.replace("<br/>", "")
            com = reMarkdownLink.sub(
                r"\1(https://spelunky-fyi.github.io/overlunky/\2)", com
            )
            print(f"---{com}")


def print_af(lf, af):
    if lf["comment"] and "NoDoc" in lf["comment"][0]:
        return
    ret = replace_all(af["return"]) or "nil"
    name = lf["name"]
    typed_params, params = cpp_params_to_emmy_lua(af["param"])
    print_comment(lf if lf["comment"] else af)
    print_func(name, params, ret, typed_params)


def print_lf(lf):
    if rpc_funcs := ps.rpcfunc(lf["cpp"]):
        for af in rpc_funcs:
            print_af(lf, af)
    elif not (lf["name"].startswith("on_") or lf["name"] in ps.not_functions):
        m = re.search(r"\(([^\{]*)\)\s*->\s*([^\{]*)", lf["cpp"])
        m2 = re.search(r"\(([^\{]*)\)", lf["cpp"])
        ret = "nil"
        typed_params = ""
        params = ""
        if m:
            ret = m.group(2) or "nil"
        if m or m2:
            params = (m or m2).group(1)
            typed_params, params = cpp_params_to_emmy_lua(
                params, lf["cb_signature"] if "cb_signature" in lf else ""
            )
        name = lf["name"]
        print_comment(lf)
        print_func(name, params, ret, typed_params)


def main():
    gu.setup_stdout("game_data/spel2.lua")

    print(
        """---@meta
---@diagnostic disable: duplicate-doc-alias

---@class Meta
---@field name string
---@field version string
---@field description string
---@field author string

---@type Meta
meta = nil

---@type StateMemory
state = nil
---@type GameManager
game_manager = nil
---@type Online
online = nil
---@type Player[]
players = nil
---@type SaveData
savegame = nil
---@type any
options = nil
---@type PRNG
prng = nil

---Create a global `exports` table and put stuff in it,
---and other scripts will be able to `import` your script like a library
---@class Exports

---@type Exports
exports = nil

---The json library converts tables to json and json to tables
---Check https://github.com/rxi/json.lua for more information
---@class Json
---@field decode fun(str: string): table @Decode a json string into a table
---@field encode fun(tbl: table): string @Encode a table into a json string
---@type Json
json = nil

io.open_data = io.open
io.open_mod = io.open
os.remove_data = os.remove
os.remove_mod = os.remove
""")

    print("\n-- Functions\n")
    print(
        """
---Return any type of object or multiple objects as a debug string.
---@vararg any
---@return string
function inspect(...) end
---Formatting function, use e.g. as f"my_var = {my_var}"
---@param f_string string
---@return string
function f(f_string) end
---Formatting function, use e.g. as F"my_var = {my_var}"
---@param f_string string
---@return string
function F(f_string) end
"""
    )

    for lf in ps.funcs:
        if lf["comment"] and "NoDoc" in lf["comment"][0]:
            continue
        print_lf(lf)

    print("\n--## Deprecated Functions\n")
    for lf in ps.deprecated_funcs:
        lf["comment"].pop(0) # "Deprecated" line
        if lf["comment"] and "NoDoc" in lf["comment"][0]:
            continue

        if lf["comment"]:
            lf["comment"][0] = '@deprecated ' + lf["comment"][0]
        else:
            ps.print_console(f"Deprecated function {lf['name']} missing deprecation message")
            lf["comment"].insert(0, '@deprecated')

        if m := re.search(r"lua\[\"(.*)\"\]", lf["cpp"]):
            proxy_name = m.group(1)
            proxy_lf = next((x for x in ps.funcs if x["name"] == proxy_name), None)
            if proxy_lf is None:
                ps.print_console(
                    f"Deprecated function {lf['name']} forwards to unknown function "
                    f"{proxy_name}, skipping. Is {proxy_name} NoDoc'd or itself deprecated?"
                )
                continue
            lf["cpp"] = proxy_lf["cpp"]

        print_lf(lf)

    type_static_funcs = {}
    print("\n--## Types\ndo\n")
    for type in ps.types:
        if "comment" in type and "NoDoc" in type["comment"]:
            continue
        print("---@class " + type["name"], end="")
        if type["base"]:
            bases = type["base"].split(",")
            print(" : " + bases[-1], end="")
        print()
        index = 0
        for var in type["vars"]:
            if "comment" in var and var["comment"] and "NoDoc" in var["comment"][0]:
                index += 1
                continue
            comment_str = (
                (" @" + "<br/>".join(var["comment"]))
                if "comment" in var and var["comment"]
                else ""
            )
            if "function" in var and var["function"]:
                signature = var["signature"]
                m = re.search(r"\s*(.*)\s+([^\(]*)\((.*)\)", signature)
                if m:
                    ret = fix_return(m.group(1)) or "nil"
                    name = m.group(2)
                    params = cpp_params_to_emmy_lua_fun(m.group(3))
                    var_name = var["name"]
                    if ret.startswith("static"):
                        ret = ret.split("static", 1)[1].strip()
                        if type["name"] not in type_static_funcs:
                            type_static_funcs[type["name"]] = []
                        type_static_funcs[type["name"]].append(
                            {
                                "name": name,
                                "params": m.group(3),
                                "ret": ret,
                                "comment": var["comment"]
                            }
                        )
                        continue
                    if "overloads" in type and var_name in type["overloads"]:
                        type["overloads"][var_name].append(
                            {
                                "name": name,
                                "params": m.group(3),
                                "ret": ret,
                                "comment": var["comment"]
                            }
                        )
                        index += 1
                        continue
                    elif (
                        index + 1 < len(type["vars"])
                        and type["vars"][index + 1]["name"] == var_name
                    ):
                        if "overloads" not in type:
                            type["overloads"] = {}
                        type["overloads"][var_name] = [
                            {
                                "name": name,
                                "params": m.group(3),
                                "ret": ret,
                                "comment": var["comment"]
                            }
                        ]
                        index += 1
                        continue
                    elif params:
                        if (
                            "cb_signature" in var
                            and var["cb_signature"]
                            and "function" in params
                        ):
                            cb_signatures = var["cb_signature"]
                            if len(cb_signatures) == 1:
                                cb_signature = next(iter(cb_signatures.values()))
                                params = params.replace(
                                    "function", get_emmylua_signature(cb_signature)
                                )
                            else:
                                for cb_name, cb_signature in cb_signatures.items():
                                    params = params.replace(
                                        f"{cb_name}: function",
                                        f"{cb_name}: {get_emmylua_signature(cb_signature)}",
                                    )
                        signature = f"---@field {name} fun(self, {params}): {ret}"
                    else:
                        signature = f"---@field {name} fun(self): {ret}"
                signature = signature.strip()
                print("    " + signature + comment_str)
            elif "signature" in var:
                [var_type, var_name] = var["signature"].rsplit(" ", 1)
                arr_m = reArr.match(var_type)
                arr_size = arr_m[4] if arr_m else None
                var_type = replace_all(var_type)
                if arr_size:
                    var_type = f"{var_type} @size: {arr_size}"
                elif var_name.endswith("]"):
                    if var_type == "char":
                        var_type = "string"
                    else:
                        arr_size = var_name[var_name.find("[") + 1 : -1]
                        var_type = f"{var_type}[] @size: {arr_size}"
                    var_name = var_name.split("[")[0]
                print(f"    ---@field {var_name} {var_type.strip()}{comment_str}")
            else:
                var_name = var["name"]
                var_cpp_type = var["type"]
                print(f"    ---@field {var_name} any @{var_cpp_type}{comment_str}")
            index += 1
        if "overloads" in type:
            print(f"local {type['name']} = nil")
            for overload_name, funcs in type["overloads"].items():
                func_name = f"{type['name']}:{overload_name}"
                for overload in funcs:
                    typed_params, params = cpp_params_to_emmy_lua(overload["params"])
                    print_comment(overload)
                    print_func(func_name, params, overload["ret"], typed_params)
        print()

    print("end\n--## Static class functions")

    for name, funcs in type_static_funcs.items():
        print(f"\n{name} = nil")
        for func in funcs:
            if "comment" in func and func["comment"] and "NoDoc" in func["comment"][0]:
                continue
            typed_params, params = cpp_params_to_emmy_lua(func["params"])

            new_name = f"{name}:{func['name']}"

            print_comment(func)
            print_func(new_name, params, name, typed_params)

    print("\n--## Constructors")

    for name, overloads in ps.constructors.items():
        if name not in type_static_funcs:
            print(f"\n{name} = nil")
        for ctor in overloads:
            if "comment" in ctor and ctor["comment"] and "NoDoc" in ctor["comment"][0]:
                continue
            typed_params, params = cpp_params_to_emmy_lua(ctor["signature"])

            new_name = f"{name}:new"

            print_comment(ctor)
            print_func(new_name, params, name, typed_params)

    print("\n--## Enums\n")
    enumStr = ""
    data = open("./game_data/lua_enums.txt", "r", encoding="latin-1").read()
    match_i = re.finditer(r"(?:^|\n)(([A-Z_]+?) = {\n(?! *__)[\s\S]+?\n})", data)

    for match in match_i:
        enumStr += f"\n{match.group(1)}\n---@alias {match.group(2)} integer"

    print(enumStr)

    # EXTRA THINGS
    print(
        """local MAX_PLAYERS = 4

---@class Logic

---@alias OnlinePlayerShort any
---@alias UdpServer any
---@alias SpearDanglerAnimFrames any
---@alias OnlineLobbyScreenPlayer any
---@alias SoundCallbackFunction function"""
    )

    print("\n--## Aliases\n")
    print("---@alias IMAGE number")
    for alias in ps.aliases:
        name = alias["name"]
        type = alias["type"]
        print(f"---@alias {name} {type}")

    gu.cleanup_stdout()

    # Replace some things
    final_replace_stuff = {
        "---@field find_all_short_tile_codes fun(self, layer: LAYER, short_tile_code: SHORT_TILE_CODE): Array<tuple<integer, integer, LAYER>>": "---@field find_all_short_tile_codes fun(self, layer: LAYER, short_tile_code: SHORT_TILE_CODE): integer[][]",
        "---@field keydown any @keydown": "---@field keydown fun(key: number | string): boolean",
        "---@field keypressed any @keypressed": "---@field keypressed fun(key: number | string, repeat?: boolean ): boolean",
        "---@field keyreleased any @keyreleased": "---@field keyreleased fun(key: number | string): boolean",
        "---@field user_data fun(self): nil": "---@field user_data table?",
        """---@param number> p tuple<number,
---@return Vec2
function Vec2.new(self, number> p) end""": "",
    }

    with open("./game_data/spel2.lua", "r", encoding="utf-8") as file:
        declarations_text = file.read()

    for find, replacement in final_replace_stuff.items():
        declarations_text = declarations_text.replace(find, replacement)

    with open("./game_data/spel2.lua", "w", newline="\n", encoding="utf-8") as file:
        file.write(declarations_text)


main()
