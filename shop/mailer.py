import os


def send_digest(player: dict, lines: list[str]) -> dict:
    host = os.environ["SMTP_HOST"]
    port = int(os.environ.get("SMTP_PORT", "587"))
    return {"to": player["id"], "via": f"{host}:{port}", "lines": len(lines)}
