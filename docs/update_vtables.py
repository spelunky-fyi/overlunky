import sys
import json
import urllib.request
from typing import Any

# Download VirtualTableData.json from the x64dbg github repo
url = "https://raw.githubusercontent.com/spelunky-fyi/Spelunky2X64DbgPlugin/refs/heads/master/resources/VirtualTableData.json"
response = urllib.request.urlopen(url)
vtables: list[dict[str, Any]] = json.loads(response.read().decode("utf-8"))

sys.stdout = open(f"extra/virtual-availability.md", "w", newline="\n", encoding="utf-8")

print("""#Virtual availability

The table below indicates which of the hook functions of the Lua API are available for each entity. It is important to not hook a function that does not exist. 
The reason for this is because the "non existent" ones are shared among many objects/entities, so if you hooked that one, you'd potentially be hooking functionality of totally
unrelated objects in the game.

Entity|on_collision1|on_collision2|on_open|on_damage|on_kill|on_destroy|statemachine
---|---|---|---|---|---|---|---""")

for v in vtables:
    if any(v["name"].startswith(n) for n in ["THEME_", "LOGIC_", "SCREEN_", "QUEST_"]):
        continue
    print(
        "|".join(
            [
                v["name"],
                "col1" if v["collision1"] else "",
                "col2" if v["collision2"] else "",
                "open" if v["open"] else "",
                "dmg" if v["damage"] else "",
                "kill" if v["kill"] else "",
                "dstry" if v["destroy"] else "",
                "stmchn" if v["statemachine"] else "",
            ]
        )
    )


with open(
    "../src/game_api/virtual_table.hpp", mode="r", encoding="utf-8", newline=""
) as f:
    lines = f.readlines()

start_idx = next(
    i for i, line in enumerate(lines) if "enum class VTABLE_OFFSET" in line
)
end_idx = next(
    i for i, line in enumerate(lines[start_idx:], start=start_idx) if "}" in line
)
# +3 to skip the opening bracket and NONE = 0
lines[start_idx + 3 : end_idx] = [
    (
        f"    {v['name']} = {v['offset']},\r\n"
        if v["offset"] != 0
        else f"    // {v['name']} = UNKNOWN,\r\n"
    )
    for v in vtables
]

with open(
    "../src/game_api/virtual_table.hpp", mode="w", encoding="utf-8", newline=""
) as f:
    f.writelines(lines)
