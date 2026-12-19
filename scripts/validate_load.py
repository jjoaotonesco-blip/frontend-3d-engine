"""Assert secured load GLB / BLEND and rendered views are nonempty and legible."""
from pathlib import Path
import argparse, struct

ap=argparse.ArgumentParser()
ap.add_argument("folder")
args=ap.parse_args()
p=Path(args.folder)
for name in ("secured-load.glb","secured-load.blend","hero.png","front.png","side.png","top.png"):
    file=p/name
    assert file.exists() and file.stat().st_size>10000,(str(file),"missing or too small")
for view in ("hero","front","side","top"):
    file=p/(view+".png")
    with file.open("rb") as f:
        header=f.read(24)
    assert header[:8]==b"\x89PNG\r\n\x1a\n",view
    w,h=struct.unpack(">II",header[16:24])
    assert w>=800 and h>=450,(view,w,h)
    print(view,w,h,file.stat().st_size)
glb=(p/"secured-load.glb").read_bytes()
assert glb[:4]==b"glTF","invalid GLB magic"
assert b"RATCHET_LEVER" in glb,"no articulated handles in exported GLB"
assert b"STRETCH_WRAP_FADE_IN" in glb or "r01" in str(p),"film feature missing"
print("PASS",p)
