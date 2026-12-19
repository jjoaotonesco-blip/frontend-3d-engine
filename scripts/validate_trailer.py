from pathlib import Path
import argparse,struct
p=Path(argparse.ArgumentParser().parse_args().unused) if False else None
a=argparse.ArgumentParser();a.add_argument("folder");p=Path(a.parse_args().folder)
for n in ("trailer-cutaway.blend","trailer-cutaway.glb","cutaway.png","side.png","rear.png","door-open.png","roof-frame.png"):
 f=p/n;assert f.exists() and f.stat().st_size>10000,n
for n in ("cutaway.png","side.png","rear.png","door-open.png","roof-frame.png"):
 b=(p/n).read_bytes()[:24];assert b[:8]==b"\x89PNG\r\n\x1a\n",n
 w,h=struct.unpack(">II",b[16:24]);assert w>=800 and h>=450
g=(p/"trailer-cutaway.glb").read_bytes()
assert g[:4]==b"glTF"
for n in (b"REAR_DOOR_RIGHT_HINGE_ANIMATION",b"REAR_DOOR_LEFT_HINGE_ANIMATION",b"forged floor lashing eye"):
 assert n in g,n
print("TRAILER PASS",p)
