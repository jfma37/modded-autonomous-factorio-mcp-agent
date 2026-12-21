"""Blueprint string <-> JSON. A string is '0' + base64(zlib(json))."""
import base64, json, zlib


MAX_BYTES = 128 * 1024 * 1024  # decompressed; the whole-network blueprint is about 15 MB


def inflate(data: bytes) -> bytes:
    """zlib.decompress with a size limit, so that a small crafted string cannot fill the memory."""
    d = zlib.decompressobj()
    out = d.decompress(data, MAX_BYTES + 1)
    if len(out) > MAX_BYTES:
        raise ValueError(f"blueprint is larger than {MAX_BYTES} bytes decompressed")
    if not d.eof:
        raise ValueError("blueprint string is cut off")
    return out


def decode(s: str) -> dict:
    s = s.strip()
    if not s.startswith("0"):
        raise ValueError("blueprint string must start with '0'")
    return json.loads(inflate(base64.b64decode(s[1:])))


def encode(obj: dict) -> str:
    raw = json.dumps(obj, separators=(",", ":")).encode()
    return "0" + base64.b64encode(zlib.compress(raw, 9)).decode()
