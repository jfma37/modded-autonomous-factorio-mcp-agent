"""Blueprint string <-> JSON. A string is '0' + base64(zlib(json))."""
import base64, json, zlib


def decode(s: str) -> dict:
    s = s.strip()
    if not s.startswith("0"):
        raise ValueError("blueprint string must start with '0'")
    return json.loads(zlib.decompress(base64.b64decode(s[1:])))


def encode(obj: dict) -> str:
    raw = json.dumps(obj, separators=(",", ":")).encode()
    return "0" + base64.b64encode(zlib.compress(raw, 9)).decode()
