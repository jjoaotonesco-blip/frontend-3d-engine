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

def cab_body(mat):
 # Sloped cab silhouette lofted across width; avoids a rectangular toy-cab block.
 outline=[(-5.44,.95),(-5.52,1.34),(-5.49,2.40),(-5.27,3.47),
          (-5.09,3.57),(-2.83,3.57),(-2.67,3.38),(-2.67,.91)]
 n=len(outline)
 points=[(x,y,z) for y in (-1.215,1.215) for x,z in outline]
 faces=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
 faces += [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
 mesh=bpy.data.meshes.new("aerodynamic cab hull")
 mesh.from_pydata(points,[],faces);mesh.update()
 obj=bpy.data.objects.new("aerodynamic cab body",mesh)
 bpy.context.collection.objects.link(obj)
 obj.data.materials.append(mat)
 bevel=obj.modifiers.new("gently radiused body edges","BEVEL")
 bevel.width=.145;bevel.segments=5
 obj.modifiers.new("weighted shading","WEIGHTED_NORMAL")
 return obj

def wheel_arch(x,side,m):
 curve=bpy.data.curves.new("wheel arch curve","CURVE")
 curve.dimensions="3D";curve.bevel_depth=.061;curve.bevel_resolution=4
 spline=curve.splines.new("POLY")
 spline.points.add(20)
 for i,p in enumerate(spline.points):
  a=math.pi*i/20
  p.co=(x+.66*math.cos(a),side*1.26,.59+.66*math.sin(a),1)
 obj=bpy.data.objects.new("sculpted wheel arch trim",curve)
 bpy.context.collection.objects.link(obj);obj.data.materials.append(m)
 return obj

def wheel(x,side,rubber,alloy,detail):
 y=side*1.14
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.54,depth=.34,
  location=(x,y,.58),rotation=(math.pi/2,0,0))
 o=bpy.context.object;o.name="tire tread";o.data.materials.append(rubber)
 bevel=o.modifiers.new("soft tire edge","BEVEL");bevel.width=.05;bevel.segments=3
 bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.31,depth=.035,
  location=(x,side*1.33,.58),rotation=(math.pi/2,0,0))
 bpy.context.object.name="recessed wheel well";bpy.context.object.data.materials.append(rubber)
 bpy.ops.mesh.primitive_torus_add(major_segments=64,minor_segments=12,
  major_radius=.265,minor_radius=.018,location=(x,side*1.352,.58),rotation=(math.pi/2,0,0))
 bpy.context.object.name="polished alloy rim ring";bpy.context.object.data.materials.append(alloy)
 bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.122,depth=.055,
  location=(x,side*1.361,.58),rotation=(math.pi/2,0,0))
 bpy.context.object.name="raised wheel central hub";bpy.context.object.data.materials.append(alloy)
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
 ivory=mat("deep sea-green metal enamel",(.22,.37,.39),.37,.25)
 cargo=mat("semi-trailer painted panel",(.86,.85,.81),.1,.35)
 rubber=mat("graphite rubber",(.024,.028,.029),0,.80)
 alloy=mat("brushed aluminium",(.40,.44,.47),.78,.26)
 glass=mat("smoked glazing",(.025,.055,.075),.25,.13)
 amber=mat("amber safety marker",(1,.40,.08),0,.21)
 red=mat("rear brake light",(.65,.02,.026),0,.23)
 head=mat("headlamp lens",(.9,.95,1),.2,.12)
 cab_body(ivory)
 cube("cab aerodynamic roof spoiler",(-3.17,0,3.59),(1.05,2.40,.17),ivory,.09)
 pane("windscreen border",[(-5.51,-1.04,2.48),(-5.29,-1.04,3.52),(-5.29,1.04,3.52),(-5.51,1.04,2.48)],rubber)
 pane("windscreen",[(-5.535,-.985,2.53),(-5.308,-.985,3.48),(-5.308,.985,3.48),(-5.535,.985,2.53)],glass)
 cube("windscreen lower sculpted panel",(-5.55,0,2.39),(.09,2.09,.12),ivory,.03)
 for side in (-1,1):
  y=side*1.232
  pane("side glazing",[(-5.05,y,2.57),(-5.04,y,3.37),(-3.52,y,3.37),(-3.34,y,2.62)],glass)
  cube("door seam",(-3.34,side*1.244,1.91),(.025,.033,1.18),rubber)
  cube("side window pillar",(-4.20,side*1.253,3.00),(.075,.036,.80),ivory,.015)
  wheel_arch(-3.55,side,ivory)
  cube("slim metallic waistline",(-3.53,side*1.257,2.37),(1.56,.024,.038),alloy,.01)
  cube("aerodynamic door sill",(-4.19,side*1.268,1.28),(.82,.08,.14),ivory,.047)
  cube("rear cab intake",(-2.87,side*1.245,2.85),(.12,.035,.28),rubber,.019)
  cube("door handle",(-3.76,side*1.26,2.20),(.24,.041,.045),alloy,.01)
  cube("cab step",(-4.05,side*1.32,.93),(1.02,.35,.13),alloy,.026)
  cube("mirror arm",(-5.04,side*1.42,2.93),(.12,.48,.07),rubber,.02)
  cube("mirror housing",(-4.96,side*1.69,2.99),(.33,.19,.53),rubber,.08)
  cube("fuel tank",(-1.68,side*.9,.90),(.87,.41,.49),alloy,.11)
  cube("trailer side rail",(2.25,side*1.24,1.42),(8.42,.09,.13),alloy,.01)
  for x in (-3.55,-.66,4.84,5.78,6.65):wheel(x,side,rubber,alloy,rev)
  if rev>=2:
   for x in (-.66,4.84,5.78,6.65):
    cube("wheel splash guard",(x,side*1.18,1.15),(1.17,.54,.11),rubber,.035)
 cube("tractor chassis",(-2.39,0,1.0),(5.4,1.20,.31),rubber,.055)
 cube("front bumper",(-5.50,0,1.09),(.22,2.42,.37),rubber,.09)
 cube("aerodynamic chin under grille",(-5.60,0,1.33),(.12,1.78,.12),ivory,.035)
 cube("upper front fascia",(-5.56,0,2.37),(.12,1.86,.19),ivory,.055)
 cube("large recessed grille",(-5.566,0,1.85),(.08,1.83,.80),rubber,.06)
 for z in (1.56,1.70,1.84,1.98,2.12):
  cube("grille metal slat",(-5.623,0,z),(.04,1.78,.036),alloy,.01)
 for side in (-1,1):
  cube("headlamp bezel",(-5.54,side*1.08,1.74),(.10,.36,.29),rubber,.045)
  cube("front headlamp",(-5.618,side*1.08,1.74),(.035,.28,.13),head,.027)
  cube("front indicator",(-5.612,side*1.03,1.38),(.034,.32,.045),amber,.009)
  cube("upper LED light bar",(-5.61,side*1.10,1.86),(.044,.30,.037),head,.008)
 cube("fifth wheel coupling",(-.62,0,1.24),(.89,1.48,.15),alloy,.09)
 for side in (-1,1):
  cube("tractor side fairing",(-1.48,side*1.23,1.05),(.73,.09,.38),ivory,.06)
 cube("semi trailer cargo shell",(2.55,0,2.71),(8.77,2.5,2.59),cargo,.085)
 cube("trailer lower metal frame",(2.55,0,1.41),(8.77,2.53,.1),alloy,.012)
 cube("trailer roof edge",(2.55,0,4.0),(8.77,2.54,.06),alloy,.01)
 for side in (-1,1):
  cube("subtle graphic upper band",(2.57,side*1.275,3.82),(8.52,.024,.16),ivory,.012)
  cube("loading deck reflectance stripe",(2.55,side*1.28,1.64),(8.50,.032,.055),alloy,.008)
  for z in (.76,1.03):
   cube("under-run side guard",(1.52,side*1.20,z),(3.38,.085,.075),alloy,.015)
  for x in (.12,2.90):
   cube("under-run vertical stanchion",(x,side*1.20,.91),(.085,.085,.52),alloy,.01)
 for x in (-1.67,.81,3.50,6.75):
  for side in (-1,1):
   cube("trailer panel seam",(x,side*1.265,2.7),(.024,.012,2.41),cargo,.008)
 cube("rear door seam",(6.96,0,2.7),(.045,.047,2.45),rubber)
 for side in (-1,1):
  cube("rear door locking bar",(6.994,side*.68,2.73),(.038,.055,2.30),alloy,.01)
  cube("rear brake light",(7.05,side*1.02,1.42),(.039,.31,.16),red,.014)
  for x in (-1.4,1.8,5.1,6.48):
   cube("amber trailer reflector",(x,side*1.284,1.49),(.15,.024,.065),amber,.007)
 if rev>=3:
  for side in (-1,1):
   cube("rear three-axle mudguard",(5.73,side*1.09,1.20),(3.25,.28,.09),rubber,.025)
   for z in (1.96,3.3):
    cube("rear door hinge",(7.017,side*.91,z),(.06,.14,.15),alloy,.01)
  cube("rear under-run bar",(7.08,0,.83),(.13,2.28,.13),alloy,.02)
  for side in (-1,1):
   for z in (1.69,2.12,2.59,3.10):
    cube("rear cargo door hinge",(7.05,side*.95,z),(.11,.12,.075),alloy,.013)
   cube("rear conspicuity panel",(7.075,side*.82,1.56),(.035,.31,.05),amber,.009)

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
 bpy.context.view_layer.objects.active=bpy.data.objects.get("studio floor")
 if bpy.context.view_layer.objects.active: bpy.context.view_layer.objects.active.is_shadow_catcher=True
 target=Vector((.75,0,2.2))
 for name,pos in {"front":(-22,0,5),"side":(0,-22,7),"rear":(25,0,5),"isometric":(-13,-18,12)}.items():
  cam.data.ortho_scale=12.4 if name in ("front","rear") else (15.8 if name=="isometric" else 16.5)
  cam.location=pos;cam.rotation_euler=(target-cam.location).to_track_quat("-Z","Y").to_euler()
  scene.render.filepath=str((out/(name+".png")).resolve())
  bpy.ops.render.render(write_still=True)
 # Also render one inspectable studio view, preserving alpha PNGs for slides.
 scene.render.film_transparent=False
 floor=bpy.data.objects.get("studio floor")
 if floor: floor.is_shadow_catcher=False
 cam.data.ortho_scale=15.8
 cam.location=(-13,-18,12)
 cam.rotation_euler=(target-cam.location).to_track_quat("-Z","Y").to_euler()
 scene.render.filepath=str((out/"isometric-studio.png").resolve())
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
