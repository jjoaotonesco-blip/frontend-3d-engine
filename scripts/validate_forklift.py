from pathlib import Path
import argparse, struct
ap=argparse.ArgumentParser();ap.add_argument("dir");a=ap.parse_args()
p=Path(a.dir)
for n in ("forklift.glb","forklift.blend","hero.png","front.png","side.png","rear.png"):
    file=p/n
    assert file.exists() and file.stat().st_size>10000,n
for n in ("hero.png","front.png","side.png","rear.png"):
    b=(p/n).read_bytes()[:24]
    assert b[:8]==b"\x89PNG\r\n\x1a\n",n
    x,y=struct.unpack(">II",b[16:24])
    assert x>=800 and y>=450,(n,x,y)
b=(p/"forklift.glb").read_bytes()
assert b[:4]==b"glTF","invalid GLB"
for name in (b"CARRIAGE_LIFT_ANIMATION",b"MAST_PIVOT_TILT_ANIMATION",b"forged horizontal fork blade"):
    assert name in b,("export missing",name)
print("VALIDATED",p)
