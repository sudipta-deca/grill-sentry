from pathlib import Path

ASSET_DIR = Path(__file__).parent / "assets"


def read_asset(name: str) -> str:
    return (ASSET_DIR / name).read_text()
