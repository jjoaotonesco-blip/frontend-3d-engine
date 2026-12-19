#!/usr/bin/env python3
"""Select a 3D geometry engine by task, not as a universal default."""
import argparse, json, shutil, subprocess
from pathlib import Path

PROFILES={
 "vehicle":{"engine":"blender","reason":"Curved shell, multiple PBR materials, intricate geometry and premium studio lighting."},
 "industrial":{"engine":"blender","reason":"Detailed machinery and physically based surfaces."},
 "bracket":{"engine":"sculta","reason":"Fast dimensioned, watertight mechanical primitive/boolean geometry."},
 "diagram":{"engine":"sculta","reason":"Simple procedural geometry and orthographic view."},
 "reconstruction":{"engine":"triposr_optional","reason":"Image-derived shapes; CPU feasibility, memory and quality remain unverified."},
}

def select(task):
 if task not in PROFILES:
  raise ValueError(f"Unknown task '{task}'; choose {', '.join(PROFILES)}")
 return PROFILES[task]

def main():
 parser=argparse.ArgumentParser()
 parser.add_argument("task",choices=list(PROFILES))
 parser.add_argument("--out",type=Path,default=Path("output/geometry"))
 parser.add_argument("--sculta",default="sculta",help="Path to previously installed Sculta 0.4.7 CLI")
 args=parser.parse_args()
 info=select(args.task); print(json.dumps(info,indent=2))
 if info["engine"]=="blender":
  subprocess.run(["python","engine/truck.py","--out",str(args.out)],check=True)
 elif info["engine"]=="sculta":
  args.out.mkdir(parents=True,exist_ok=True)
  script=Path("examples/geometry/technical-bracket.sculta")
  if args.task=="diagram":script=Path("examples/geometry/technical-bracket.sculta")
  executable=shutil.which(args.sculta) if "/" not in args.sculta else args.sculta
  if not executable: raise SystemExit("Install Sculta separately; do not vendor GPL binary.")
  subprocess.run([executable,"eval","--scene","--strict",
      "--out",str(args.out/"bracket.glb"),"--render",str(args.out/"bracket.png"),
      "--size","640",str(script)],check=True)
 else:
  raise SystemExit("TripoSR is optional and not yet CPU-benchmarked; no fake reconstruction was generated.")

if __name__=="__main__":main()
