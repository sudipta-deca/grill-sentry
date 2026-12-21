import json
from pathlib import Path

RULES = json.loads((Path(__file__).parent / "data" / "promo_rules.json").read_text())


def eligible_promos(player: dict) -> list[str]:
    out = []
    for name, src in RULES.items():
        scope = {"player": player}
        exec(compile(src, f"<promo-rule:{name}>", "exec"), {}, scope)
        if scope["eligible"]:
            out.append(name)
    return out
