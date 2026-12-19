"""CPU procedural articulated truck, Blender 4.5. Illustrative, not certified CAD."""
import argparse, math
from pathlib import Path
import bpy
from mathutils import Vector

def mat(name,color,metal=0,rough=.42):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
 p=m.node_tree.nodes.get("Principled BSDF")
 p.inputs["Base Color"].default_value=(*color,1)
 p.inputs["Metallic"].default_value=metal
 p.inputs["Roughness"].default_value=rough
 return m

def cube(name,xyz,size,m,bevel=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=xyz)
 o=bpy.context.object;o.name=name;o.dimensions=size
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 o.data.materials.append(m)
 if bevel:
  mod=o.modifiers.new("rounded manufactured edge","BEVEL")
  mod.width=bevel;mod.segments=3
  o.modifiers.new("smooth normal","WEIGHTED_NORMAL")
 return o

def pane(name,pts,m):
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(pts,[],[tuple(range(len(pts)))])
 mesh.update();o=bpy.data.objects.new(name,mesh);bpy.context.collection.objects.link(o)
 o.data.materials.append(m)
 o.modifiers.new("glass thickness","SOLIDIFY").thickness=.016
 return o

def wheel(x,side,rubber,alloy,detail):
 y=side*1.14
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.54,depth=.34,
  location=(x,y,.58),rotation=(math.pi/2,0,0))
 o=bpy.context.object;o.name="tire tread";o.data.materials.append(rubber)
 bevel=o.modifiers.new("soft tire edge","BEVEL");bevel.width=.05;bevel.segments=3
 bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.31,depth=.035,
  location=(x,side*1.33,.58),rotation=(math.pi/2,0,0))
 bpy.context.object.name="alloy wheel";bpy.context.object.data.materials.append(alloy)
 if detail>=2:
  for i in range(8):
   a=math.tau*i/8
   bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.033,
    location=(x+.23*math.cos(a),side*1.36,.58+.23*math.sin(a)))
   bpy.context.object.name="rim lug";bpy.context.object.data.materials.append(alloy)
 if detail>=3:
  for offs in (-.11,0,.11):
   bpy.ops.mesh.primitive_torus_add(major_segments=64,minor_segments=8,
    major_radius=.50,minor_radius=.01,location=(x,y+offs,.58),rotation=(math.pi/2,0,0))
   bpy.context.object.name="tread groove";bpy.context.object.data.materials.append(rubber)

def make(rev):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 ivory=mat("ivory enamel",(.78,.82,.79),.2,.28)
 cargo=mat("semi-trailer painted panel",(.86,.85,.81),.1,.35)
 rubber=mat("graphite rubber",(.038,.044,.048),0,.88)
 alloy=mat("brushed aluminium",(.53,.58,.60),.77,.27)
 glass=mat("smoked glazing",(.07,.17,.19),.25,.18)
 amber=mat("amber safety marker",(1,.40,.08),0,.21)
 red=mat("rear brake light",(.65,.02,.026),0,.23)
 head=mat("headlamp lens",(.9,.95,1),.2,.12)
 cube("cab outer shell",(-4,0,2.14),(2.65,2.43,2.84),ivory,.27)
 cube("cab roof deflector",(-3.45,0,3.54),(1.72,2.48,.29),ivory,.14)
 cube("windscreen gasket",(-5.36,0,3.01),(.09,2.15,1.02),rubber,.06)
 pane("windscreen",[(-5.44,-1,2.51),(-5.32,-1,3.48),(-5.32,1,3.48),(-5.44,1,2.51)],glass)
 cube("windscreen divider",(-5.42,0,3.01),(.07,.046,.99),rubber)
 for side in (-1,1):
  y=side*1.232
  pane("side glazing",[(-5.05,y,2.59),(-5.03,y,3.37),(-3.42,y,3.37),(-3.32,y,2.59)],glass)
  cube("door seam",(-3.39,side*1.24,1.92),(.029,.03,1.18),rubber)
  cube("door handle",(-3.76,side*1.26,2.20),(.24,.041,.045),alloy,.01)
  cube("cab step",(-4.05,side*1.32,.93),(1.02,.35,.13),alloy,.026)
  cube("mirror arm",(-5.04,side*1.42,2.93),(.12,.48,.07),rubber,.02)
  cube("mirror housing",(-4.96,side*1.69,2.99),(.33,.19,.53),rubber,.08)
  cube("fuel tank",(-1.68,side*.9,.90),(.87,.41,.49),alloy,.11)
  cube("trailer side rail",(2.25,side*1.24,1.42),(8.42,.09,.13),alloy,.01)
  for x in (-3.55,-1.23,-.52,3.53,5.75):wheel(x,side,rubber,alloy,rev)
  if rev>=2:
   for x in (-1.23,-.52,3.53,5.75):
    cube("wheel splash guard",(x,side*1.18,1.15),(1.17,.54,.11),rubber,.035)
 cube("tractor chassis",(-2.39,0,1.0),(5.4,1.20,.31),rubber,.055)
 cube("front bumper",(-5.44,0,1.13),(.23,2.36,.41),rubber,.07)
 cube("radiator grille",(-5.466,0,1.76),(.04,1.69,.55),rubber,.04)
 for z in (1.55,1.67,1.79,1.91):
  cube("grille metal slat",(-5.50,0,z),(.031,1.64,.027),alloy)
 for side in (-1,1):
  cube("front headlamp",(-5.548,side*1.03,1.54),(.035,.34,.15),head,.017)
  cube("front indicator",(-5.55,side*1.02,1.37),(.036,.23,.05),amber,.009)
 cube("fifth wheel coupling",(-.62,0,1.24),(.89,1.48,.15),alloy,.09)
 cube("semi trailer cargo shell",(2.55,0,2.71),(8.77,2.5,2.59),cargo,.085)
 cube("trailer lower metal frame",(2.55,0,1.41),(8.77,2.53,.1),alloy,.012)
 cube("trailer roof edge",(2.55,0,4.0),(8.77,2.54,.06),alloy,.01)
 for x in (-1.68,-.46,.76,1.98,3.2,4.42,5.64,6.83):
  for side in (-1,1):
   cube("trailer vertical rib",(x,side*1.265,2.7),(.037,.022,2.41),alloy,.01)
 cube("rear door seam",(6.96,0,2.7),(.045,.047,2.45),rubber)
 for side in (-1,1):
  cube("rear door locking bar",(6.994,side*.68,2.73),(.038,.055,2.30),alloy,.01)
  cube("rear brake light",(7.05,side*1.02,1.42),(.039,.31,.16),red,.014)
  for x in (-1.4,1.8,5.1,6.48):
   cube("amber trailer reflector",(x,side*1.284,1.49),(.15,.024,.065),amber,.007)
 if rev>=3:
  for side in (-1,1):
   for z in (1.96,3.3):
    cube("rear door hinge",(7.017,side*.91,z),(.06,.14,.15),alloy,.01)
  cube("rear under-run bar",(7.08,0,.83),(.13,2.28,.13),alloy,.02)

def export(out,samples,res):
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 bpy.ops.export_scene.gltf(filepath=str((out/"truck.glb").resolve()),export_format="GLB")
 cube("studio floor",(0,0,-.12),(150,150,.13),mat("floor",(.7,.72,.72),0,.87))
 scene=bpy.context.scene
 world=bpy.data.worlds.new("studio");scene.world=world;world.use_nodes=True
 world.node_tree.nodes["Background"].inputs["Strength"].default_value=.55
 for xyz,power,size in [((-8,-8,12),2350,8),((5,8,11),1950,8),((10,-4,9),1300,7)]:
  bpy.ops.object.light_add(type="AREA",location=xyz)
  o=bpy.context.object;o.data.energy=power;o.data.shape="DISK";o.data.size=size
  o.rotation_euler=(Vector((.4,0,2))-o.location).to_track_quat("-Z","Y").to_euler()
 bpy.ops.object.camera_add();cam=bpy.context.object;scene.camera=cam
 cam.data.type="ORTHO";cam.data.ortho_scale=16.5
 scene.render.engine="CYCLES";scene.cycles.device="CPU"
 scene.cycles.samples=samples;scene.cycles.use_denoising=True
 scene.render.resolution_x=res;scene.render.resolution_y=round(res*9/16)
 scene.render.resolution_percentage=100;scene.render.film_transparent=True
 target=Vector((.75,0,2.2))
 for name,pos in {"front":(-22,0,7),"side":(0,-22,7),"rear":(25,0,7),"isometric":(-13,-18,12)}.items():
  cam.location=pos;cam.rotation_euler=(target-cam.location).to_track_quat("-Z","Y").to_euler()
  scene.render.filepath=str((out/(name+".png")).resolve())
  bpy.ops.render.render(write_still=True)
 bpy.ops.wm.save_as_mainfile(filepath=str((out/"truck.blend").resolve()))
 print("MODEL_OUTPUT",out.resolve())

if __name__=="__main__":
 parser=argparse.ArgumentParser()
 parser.add_argument("--out",default="output/truck")
 parser.add_argument("--revision",type=int,choices=(1,2,3),default=3)
 parser.add_argument("--samples",type=int,default=16)
 parser.add_argument("--resolution",type=int,default=960)
 args=parser.parse_args()
 make(args.revision);export(args.out,args.samples,args.resolution)
