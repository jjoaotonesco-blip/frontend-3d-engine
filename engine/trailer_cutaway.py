"""Detailed 3-axle box-semitrailer cutaway for SST load inspection.
Articulated double rear doors, latch hardware, structural roof/floor rails,
wheel/brake/suspension details, tie-down anchor eyes and safety reflectors.
Educational illustration, not a homologated semi-trailer model.
"""
import argparse, math
from pathlib import Path
import bpy
from mathutils import Vector

def material(name,color,metal=0,rough=.44):
 m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*color,1)
 p=m.node_tree.nodes.get("Principled BSDF")
 p.inputs["Base Color"].default_value=(*color,1)
 p.inputs["Metallic"].default_value=metal
 p.inputs["Roughness"].default_value=rough
 return m

def cube(name,xyz,size,ma,bevel=.014):
 bpy.ops.mesh.primitive_cube_add(size=1,location=xyz)
 o=bpy.context.object;o.name=name;o.dimensions=size
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(ma)
 if bevel:
  b=o.modifiers.new("manufactured radius","BEVEL")
  b.width=min(bevel,min(size)*.3);b.segments=3
  o.modifiers.new("weighted shading","WEIGHTED_NORMAL")
 return o

def cylinder(name,loc,radius,depth,ma,rot=(0,0,0),vertices=48):
 bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=radius,depth=depth,location=loc,rotation=rot)
 o=bpy.context.object;o.name=name;o.data.materials.append(ma)
 o.modifiers.new("weighted shading","WEIGHTED_NORMAL")
 return o

def path(name,coords,ma,thickness=.016):
 c=bpy.data.curves.new(name,"CURVE");c.dimensions="3D";c.bevel_depth=thickness;c.bevel_resolution=4
 s=c.splines.new("POLY");s.points.add(len(coords)-1)
 for p,co in zip(s.points,coords):p.co=(*co,1)
 o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.data.materials.append(ma);return o

def pivot(name,pos):
 o=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(o);o.location=pos;return o

def attach(child,root):
 child.parent=root;child.matrix_parent_inverse=root.matrix_world.inverted()
 return child

def wheel(x,side,rubber,metal,rev):
 y=side*1.17
 cylinder("regional tyre carcass",(x,y,.54),.49,.31,rubber,(math.pi/2,0,0),72)
 cylinder("brake disc external",(x,side*1.345,.54),.32,.031,metal,(math.pi/2,0,0))
 cylinder("steel pressed wheel",(x,side*1.355,.54),.26,.035,metal,(math.pi/2,0,0))
 for i in range(10):
  a=i*math.tau/10
  cylinder("wheel hub lug",(x+.195*math.cos(a),side*1.385,.54+.195*math.sin(a)),
    .018,.020,metal,(math.pi/2,0,0),12)
 if rev>=2:
  for i in range(18):
   a=i*math.tau/18
   p=(x+.474*math.cos(a),y,.54+.474*math.sin(a))
   o=cube("individual truck tyre tread block",p,(.10,.25,.033),rubber,.006)
   o.rotation_euler[1]=-a
 if rev>=3:
  cylinder("hub carrier bearing",(x,side*1.398,.54),.10,.04,metal,(math.pi/2,0,0),32)

def scene(rev):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 body=material("ivory galvanised cargo box",(.79,.81,.78),.2,.36)
 light=material("roof aluminium panel",(.62,.67,.67),.63,.32)
 metal=material("brushed stainless hardware",(.39,.46,.49),.78,.26)
 chassis=material("graphite structural steel",(.075,.085,.085),.49,.49)
 rubber=material("industrial tyre rubber",(.018,.021,.022),0,.87)
 floor=material("ridged phenolic plywood floor",(.41,.30,.21),.12,.73)
 reflector=material("reflective orange marker",(.98,.31,.033),.08,.32)
 brake=material("red lens",(.69,.018,.02),.08,.24)
 warm=material("lashing point high-contrast yellow",(.92,.56,.035),.44,.36)
 # Internal frame geometry: side panel on far side, opposite intentionally cut-away.
 cube("phenolic anti-slip cargo deck", (0,0,1.05),(6.75,2.37,.13),floor,.017)
 for xx in [-3.23+i*.18 for i in range(37)]:
  cube("floor anti-slip shallow transverse groove",(xx,0,1.119),(.009,2.24,.006),chassis,.001)
 for side in (-1,1):
  cube("load-bed I beam bottom",(0,side*.88,.86),(6.80,.16,.17),chassis,.017)
  cube("extruded side sill",(0,side*1.2,1.09),(6.85,.09,.19),metal,.014)
  cube("upper box roof longitudinal extrusion",(0,side*1.20,3.54),(6.85,.11,.14),metal,.018)
  for x in (-3.29,-1.85,-.37,1.12,2.60,3.35):
   cube("interior cargo upright",(x,side*1.20,2.33),(.075,.07,2.42),metal,.008)
  for z in (1.35,1.74,2.13):
   cube("interior load restraint lashing track",(0,side*1.14,z),(6.55,.085,.044),metal,.008)
   for xx in [-2.9+i*.42 for i in range(15)]:
    cube("recessed slotted airline lashing aperture",(xx,side*1.19,z),(.11,.009,.019),chassis,.008)
  for xx in (-2.8,-1.3,0,.98,2.21):
   bpy.ops.mesh.primitive_torus_add(major_segments=40,minor_segments=12,
     major_radius=.052,minor_radius=.014,location=(xx,side*.99,1.16),rotation=(math.pi/2,0,0))
   bpy.context.object.name="forged floor lashing eye";bpy.context.object.data.materials.append(warm)
 for x in (-3.35,3.35):
  cube("heavy extruded front/rear header",(x,0,3.51),(.13,2.45,.12),metal,.015)
 for xx in (-2.9,-1.65,-.4,.85,2.1,3.15):
  cube("roof crosswise load arch",(xx,0,3.56),(.065,2.36,.055),metal,.013)
 # One high side wall, near-side only a low panel for open cutaway inspection.
 cube("far side insulated cargo panel",(0,1.24,2.36),(6.72,.09,2.23),body,.022)
 if rev>=2:
  cube("near cutaway sill panel",(0,-1.24,1.40),(6.72,.085,.63),body,.018)
  cube("near cutaway top cap",(0,-1.25,1.75),(6.72,.07,.07),metal,.009)
 else:
  cube("near cutaway side rail",(0,-1.24,1.40),(6.72,.075,.22),body,.013)
 cube("fixed nose bulkhead",(-3.39,0,2.35),(.11,2.38,2.38),body,.021)
 for side in (-1,1):
  for xx in (-2.3,-.6,1.3,2.7):
   cube("outer orange night marker",(xx,side*1.292,1.19),(.17,.025,.065),reflector,.01)
  for z in (1.47,2.72):
   cube("front lateral corner guard",(-3.37,side*1.25,z),(.13,.12,.43),metal,.022)
 # The two door leaves have REAL hinge pivots and keyed swing animation.
 for side in (-1,1):
  hinge=pivot("REAR_DOOR_%s_HINGE_ANIMATION"%("RIGHT" if side==1 else "LEFT"),(3.43,side*1.16,1.04))
  attach(cube("rear door aluminium insulated leaf",(3.43,-side*.583,1.23),
   (.085,1.16,2.36),body,.028),hinge)
  attach(cube("rear door reinforcing perimeter vertical",(3.50,-side*.07,1.23),
   (.035,.045,2.28),metal,.007),hinge)
  for y in (-side*.15,-side*.97):
   attach(cube("rear door corner profile",(3.50,y,1.23),(.04,.04,2.25),metal,.009),hinge)
  for z in (.25,1.1,2.07):
   attach(cube("door hinge forged knuckle",(3.48,-side*.035,z),(.17,.13,.105),metal,.016),hinge)
  attach(cylinder("vertical trailer door locking rod",(3.51,-side*.76,1.20),
     .022,2.07,metal),hinge)
  for z in (.30,1.65):
   attach(cube("door locking lever handle",(3.57,-side*.75,z),(.15,.26,.043),chassis,.017),hinge)
   attach(cube("door lock receiver",(3.57,-side*.76,z-.065),(.14,.11,.053),metal,.006),hinge)
  hinge.rotation_euler[2]=0
  hinge.keyframe_insert(data_path="rotation_euler",frame=1)
  hinge.rotation_euler[2]=side*math.radians(92)
  hinge.keyframe_insert(data_path="rotation_euler",frame=68)
  hinge.rotation_euler[2]=side*math.radians(92)
  hinge.keyframe_insert(data_path="rotation_euler",frame=98)
 # Heavy rear chassis, lower guard, tridem suspension.
 cube("main steel boxed chassis",(0,0,.78),(6.74,1.34,.19),chassis,.035)
 for xx in (-2.85,-1.5,0,1.57,2.42,3.18):
  cube("cargo crossmember",(xx,0,.84),(.15,2.26,.13),chassis,.015)
 for xx in (1.38,2.20,3.03):
  cylinder("axle beam",(xx,0,.54),.097,2.39,chassis,(math.pi/2,0,0))
  for side in (-1,1):
   wheel(xx,side,rubber,metal,rev)
   cube("air suspension rubber bellow",(xx,side*.88,.68),(.29,.33,.15),rubber,.064)
   cube("axle hydraulic damper",(xx-.26,side*.81,.60),(.068,.063,.49),metal,.014)
   if rev>=3:
    for i in range(6):
     cylinder("six-bolt suspension flange",(xx-.31,side*.82,.49+i*.035),.021,.028,metal,vertices=12)
 for side in (-1,1):
  cube("rear three-axle mudguard",(2.22,side*1.06,1.11),(2.47,.31,.084),chassis,.036)
  cube("rear underrun red light",(3.46,side*.98,.92),(.12,.27,.12),brake,.02)
  cube("rear lower reflector",(3.47,side*.79,1.16),(.055,.25,.048),reflector,.01)
  cube("welded side underrun guard",(-1.32,side*1.11,.57),(2.94,.085,.07),metal,.017)
  for x in (-2.64,-.25):
   cube("underrun support angle",(x,side*1.11,.74),(.10,.09,.43),metal,.012)
 cube("rear anti-underrun bumper",(3.56,0,.52),(.13,2.27,.14),metal,.023)
 if rev>=3:
  # Weather seals and fine reflective microline pattern.
  for side in (-1,1):
   cube("high-visibility chevron rear edge",(3.48,side*1.22,1.82),(.043,.047,1.64),reflector,.012)
   for z in (1.63,2.45):
    cube("upper cargo restraint fixture",(2.94,side*.97,z),(.11,.17,.10),warm,.013)
 if rev>=4:
  # Added after four-view inspection: extra mechanical detail at support/landing stage.
  for side in (-1,1):
   yy=side*.82
   cube("telescopic landing leg upper channel",(-1.88,yy,.60),(.18,.16,.68),chassis,.019)
   cube("telescopic support inner ram",(-1.88,yy,.23),(.10,.10,.46),metal,.012)
   cube("folding landing shoe",(-1.88,yy,.10),(.45,.37,.065),chassis,.019)
   cylinder("landing gearbox casing",(-1.91,side*.95,.68),.086,.16,metal,(math.pi/2,0,0))
   path("landing gear crank handle",[(-1.91,side*1.03,.69),(-1.77,side*1.15,.69),
      (-1.77,side*1.15,.55)],metal,.025)
  for xx in (-2.67,-1.69,-.70,.30,1.28,2.38):
   cube("internal lower anti-scuff wall batten",(xx,1.10,1.46),(.10,.068,.66),floor,.014)
  for xx in (-2.90,2.90):
   cube("rear cargo floor transverse anti-slip edge",(xx,0,1.13),(.057,2.17,.017),metal,.007)
 return len(bpy.data.objects)

def output(dst,revision,samples,res):
 d=Path(dst);d.mkdir(parents=True,exist_ok=True)
 s=bpy.context.scene;s.frame_start=1;s.frame_end=98;s.frame_set(1)
 bpy.ops.wm.save_as_mainfile(filepath=str((d/"trailer-cutaway.blend").resolve()))
 bpy.ops.export_scene.gltf(filepath=str((d/"trailer-cutaway.glb").resolve()),
    export_format="GLB",export_animations=True)
 cube("studio ground",(0,0,-.12),(85,85,.12),material("grey photo floor",(.16,.18,.18),0,.8))
 world=bpy.data.worlds.new("studio");world.use_nodes=True;s.world=world
 world.node_tree.nodes["Background"].inputs["Strength"].default_value=.57
 for pos,power,size in [((-6,-6,10),1900,8),((5,7,9),1600,7),((7,-3,6),900,6)]:
  bpy.ops.object.light_add(type="AREA",location=pos)
  o=bpy.context.object;o.data.energy=power;o.data.size=size
  o.rotation_euler=(Vector((0,0,1.8))-o.location).to_track_quat("-Z","Y").to_euler()
 bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam
 cam.data.type="ORTHO";cam.data.ortho_scale=9.6
 s.render.engine="CYCLES";s.cycles.samples=samples;s.cycles.use_denoising=True
 s.render.resolution_x=res;s.render.resolution_y=int(res*9/16);s.render.resolution_percentage=100
 cameras={"cutaway":(-5,-7,7),"side":(0,-11,5),"rear":(10,-2,4.0),
          "door-open":(10,-6,5),"roof-frame":(0,-5,13)}
 for name,pos in cameras.items():
  s.frame_set(80 if name=="door-open" else 1)
  cam.data.ortho_scale=11.6 if name=="door-open" else 9.6
  cam.location=pos;cam.rotation_euler=(Vector((0,0,1.7))-cam.location).to_track_quat("-Z","Y").to_euler()
  s.render.filepath=str((d/(name+".png")).resolve());bpy.ops.render.render(write_still=True)
 print("SST_TRAILER_OUTPUT",d.resolve())

if __name__=="__main__":
 p=argparse.ArgumentParser()
 p.add_argument("--out",default="output/trailer")
 p.add_argument("--revision",type=int,choices=(1,2,3,4),default=4)
 p.add_argument("--samples",type=int,default=10)
 p.add_argument("--resolution",type=int,default=960)
 a=p.parse_args();print("TRAILER_OBJECTS",scene(a.revision));output(a.out,a.revision,a.samples,a.resolution)
