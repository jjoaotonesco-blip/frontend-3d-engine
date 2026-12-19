import bpy, math, os
from mathutils import Vector
os.makedirs("output",exist_ok=True)
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(n,c,m=0,r=.4):
 a=bpy.data.materials.new(n);a.use_nodes=True;p=a.node_tree.nodes.get("Principled BSDF");p.inputs["Base Color"].default_value=(*c,1);p.inputs["Metallic"].default_value=m;p.inputs["Roughness"].default_value=r;return a
def box(n,p,d,m,b=.025,parent=None):
 bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=bpy.context.object;o.name=n;o.dimensions=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
 if b:q=o.modifiers.new("Bevel","BEVEL");q.width=b;q.segments=3;o.modifiers.new("Normals","WEIGHTED_NORMAL")
 if parent:o.parent=parent
 return o
def pivot(n,p):
 o=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(o);o.location=p;return o
def cyl(n,p,r,d,m,rot=(0,0,0)):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=d,location=p,rotation=rot);o=bpy.context.object;o.name=n;o.data.materials.append(m);q=o.modifiers.new("Edge","BEVEL");q.width=.015;q.segments=3
 for f in o.data.polygons:f.use_smooth=True
 return o
def finish(n,scale,target):
 bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath("output/"+n+".blend"));bpy.ops.export_scene.gltf(filepath=os.path.abspath("output/"+n+".glb"),export_format="GLB")
 s=bpy.context.scene;s.render.engine="CYCLES";s.cycles.device="CPU";s.cycles.samples=24;s.cycles.use_denoising=True;s.render.resolution_x=1000;s.render.resolution_y=800;s.render.resolution_percentage=100;s.render.film_transparent=True;s.world=bpy.data.worlds.new("Studio");s.world.use_nodes=True
 for p,e in [((4,-5,7),1100),((-5,3,5),900),((2,5,6),750)]:
  bpy.ops.object.light_add(type="AREA",location=p);o=bpy.context.object;o.data.energy=e;o.data.size=5;o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()
 bpy.ops.object.camera_add();c=bpy.context.object;s.camera=c;c.data.type="ORTHO";c.data.ortho_scale=scale
 for v,p in [("front",(8,0,2.5)),("side",(0,-8,2.5)),("rear",(-8,0,2.5)),("three-quarter",(6,-8,5))]:
  c.location=p;c.rotation_euler=(Vector(target)-c.location).to_track_quat("-Z","Y").to_euler();s.render.filepath=os.path.abspath("output/"+n+"-"+v+".png");bpy.ops.render.render(write_still=True)
reset()
yellow=mat("Industrial yellow",(.95,.48,.025),.25);steel=mat("Steel",(.25,.28,.31),.8);rubber=mat("Rubber",(.025,.025,.025),0,.85);seat=mat("Vinyl",(.045,.045,.045),0,.6)
box("Counterweight",(-.95,0,.65),(.85,1.15,.85),yellow,.17)
box("Chassis",(0,0,.55),(2.15,1.12,.55),yellow,.09)
box("Operator platform",(-.15,0,.88),(1.05,.95,.12),steel)
box("Seat cushion",(-.45,0,1.18),(.48,.46,.14),seat,.07)
box("Seat back",(-.69,0,1.48),(.13,.46,.55),seat,.06)
for x in [-.95,.55]:
 for y in [-.49,.49]:
  r=.33 if x>0 else .26
  cyl("Tire",(x,y,r),r,.22,rubber,(math.pi/2,0,0));cyl("Hub",(x,y+math.copysign(.12,y),r),r*.57,.035,steel,(math.pi/2,0,0))
for x in [-.95,.52]:
 for y in [-.49,.49]:box("Overhead guard post",(x,y,1.65),(.075,.075,1.65),steel)
for i in range(7):box("Roof guard",(-.22,-.48+i*.16,2.47),(1.55,.055,.07),steel)
for y in [-.36,.36]:
 box("Outer mast",(1.03,y,1.45),(.16,.12,2.65),steel)
 box("Inner mast",(1.16,y,1.45),(.09,.08,2.55),steel)
 cyl("Hydraulic cylinder",(1.0,y*.5,1.15),.065,1.8,steel)
car=pivot("Lift carriage",(1.24,0,.32))
box("Carriage crossbar",(0,0,.42),(.13,.95,.14),steel,parent=car)
for y in [-.31,.31]:
 box("Fork heel",(.07,y,.30),(.12,.12,.65),steel,parent=car)
 box("Fork blade",(.65,y,.02),(1.25,.12,.055),steel,.012,car)
box("Dashboard",(.32,0,1.25),(.35,.8,.2),rubber)
bpy.ops.mesh.primitive_torus_add(major_radius=.16,minor_radius=.025,location=(.23,0,1.48));bpy.context.object.name="Steering wheel";bpy.context.object.data.materials.append(rubber)
finish("forklift",4.7,(.3,0,1.15))
reset()
yellow=mat("Painted steel",(.95,.45,.02),.3);steel=mat("Steel",(.35,.38,.4),.8);rubber=mat("Rubber",(.03,.03,.03),0,.8)
for y in [-.27,.27]:
 box("Fork",(0,y,.10),(1.15,.16,.085),yellow,.025)
 cyl("Load roller",(.44,y,.055),.055,.12,rubber,(math.pi/2,0,0))
box("Pump housing",(-.66,0,.25),(.3,.55,.35),yellow,.06)
for y in [-.11,.11]:cyl("Steer wheel",(-.7,y,.10),.10,.08,rubber,(math.pi/2,0,0))
h=pivot("Handle pivot",(-.68,0,.25))
o=box("Tiller",(-.22,0,.45),(.055,.055,1),steel,parent=h);o.rotation_euler.y=-.45
box("Handle grip",(-.43,0,.9),(.08,.38,.08),rubber,parent=h)
finish("pallet-jack",2.5,(0,0,.5))
reset()
wood=mat("Pallet timber",(.46,.29,.13),0,.8);card=mat("Kraft board",(.55,.36,.19),0,.9);tape=mat("Packing tape",(.67,.51,.27),0,.4)
for i in range(5):box("Top deck",(0,-.36+i*.18,.13),(1.2,.14,.035),wood,.008)
for x in [-.48,0,.48]:
 for y in [-.33,0,.33]:box("Pallet block",(x,y,.07),(.14,.14,.10),wood,.008)
 box("Bottom runner",(x,0,.018),(.14,.8,.035),wood,.008)
for i in range(2):
 for j in range(2):
  for k in range(3):
   x=-.29+i*.58;y=-.19+j*.38;z=.15+.19+k*.38
   box("Carton",(x,y,z),(.565,.365,.375),card,.012)
   box("Tape seam",(x,y,z+.189),(.56,.045,.004),tape,.001)
finish("pallet-cargo",2.5,(0,0,.65))
