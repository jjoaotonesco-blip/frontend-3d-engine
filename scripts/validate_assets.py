"""Check geometry metadata and artifacts; never claim visual approval."""
import json,struct,sys
from PIL import Image
from pathlib import Path
def glb(path):
 data=Path(path).read_bytes()
 if len(data)<20:raise ValueError("GLB truncated")
 magic,version,length=struct.unpack_from("<4sII",data)
 if (magic,version,length)!=(b"glTF",2,len(data)):raise ValueError("Invalid GLB header")
 n,typ=struct.unpack_from("<I4s",data,12)
 if typ!=b"JSON":raise ValueError("GLB JSON chunk missing")
 payload=json.loads(data[20:20+n].decode("utf8"))
 names=" ".join(x.get("name","").lower() for x in payload.get("nodes",[]))
 for name in ("aerodynamic cab body","windscreen","semi trailer cargo shell","tire tread","rear door"):
  if name not in names:raise ValueError("Missing semantic feature: "+name)
 if len(payload.get("meshes",[]))<15:raise ValueError("Too few meshes")
 if len(payload.get("materials",[]))<6:raise ValueError("Too few materials")
 return len(payload["meshes"])
def png(path):
 data=Path(path).read_bytes()[:24]
 if len(data)<24 or data[:8]!=b"\x89PNG\r\n\x1a\n":raise ValueError("Invalid PNG: "+str(path))
 width,height=struct.unpack(">II",data[16:24])
 if width<640 or height<360:raise ValueError("Resolution too small")
 im=Image.open(path).convert("RGBA")
 alpha=im.getchannel("A")
 strong=alpha.point(lambda x:255 if x>180 else 0)
 box=strong.getbbox()
 if box is None:raise ValueError("No visible model pixels")
 if path.stem in ("front","rear"):
  if min(box[0],box[1],width-box[2],height-box[3])<10:
   raise ValueError(f"Model clipped by image boundary in {path.name}: {box}")
 return [width,height]
def check(folder):
 folder=Path(folder)
 result={"mesh_count":glb(folder/"truck.glb"),"renders":{}}
 if not (folder/"truck.blend").read_bytes().startswith(b"BLENDER"):raise ValueError("Invalid .blend")
 for name in ("front","side","rear","isometric"):result["renders"][name]=png(folder/(name+".png"))
 return result
if __name__=="__main__":print(json.dumps(check(sys.argv[1]),indent=2))
