"""Build kanapuro_LikkiGreenCat_99_Colorful_Skintones from its DBPF 2.1 resource index."""
import json
from pathlib import Path
from struct import pack, pack_into
import zlib

ROOT = Path(__file__).resolve().parent


def resource(name):
    path = (ROOT / "resources" / name).resolve()
    if not path.is_relative_to(ROOT / "resources"):
        raise ValueError(f"Invalid path: {name}")
    data = path.read_bytes()
    if name.endswith(".tone"):
        if len(data) != 196 or data[:5] != pack("<IB", 12, 3):
            raise ValueError(f"Unexpected tone format in {name}")
    elif name.endswith(".lrle"):
        if not data.startswith(b"LRLE"):
            raise ValueError(f"Invalid texture in {name}")
    elif name == "batch-fix.json":
        json.loads(data)
    return data


def build():
    entries = json.loads((ROOT / "index.json").read_text())
    package = bytearray(96)
    pack_into("<4sII", package, 0, b"DBPF", 2, 1)
    index = bytearray(4)
    keys = set()
    textures = {int(row[2], 16) for row in entries if row[0] == "2BC04EDF"}
    for kind, group, instance, name in entries:
        key = (int(kind, 16), int(group, 16), int(instance[:8], 16), int(instance[8:], 16))
        if key in keys:
            raise ValueError(f"Duplicate resource key for {name}")
        keys.add(key)
        data = resource(name)
        # Version 12 stores the first texture instance after the layer count.
        if kind == "0354796A" and int.from_bytes(data[5:13], "little") not in textures:
            raise ValueError(f"Missing texture for {name}")
        compressed = zlib.compress(data)
        index += pack("<7IHH", *key, len(package), len(compressed) | 0x80000000,
                      len(data), 0x5A42, 1)
        package += compressed
    pack_into("<III", package, 36, len(entries), 0, len(index))
    pack_into("<IQ", package, 60, 3, len(package))
    output = ROOT / "build" / "kanapuro_LikkiGreenCat_99_Colorful_Skintones.package"
    output.parent.mkdir(exist_ok=True)
    output.write_bytes(package + index)
    print(f"Built {output.name} with {len(entries)} resources")


if __name__ == "__main__":
    build()
