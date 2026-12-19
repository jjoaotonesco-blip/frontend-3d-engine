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
def rod(n,a,b,r,m):
 a,b=Vector(a),Vector(b);o=cyl(n,(a+b)/2,r,(b-a).length,m);o.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler();return o
reset()
concrete=mat("Concrete",(.35,.36,.37),0,.92);steel=mat("Galvanized steel",(.32,.35,.38),.8);black=mat("Rubber",(.025,.025,.025),0,.9);yellow=mat("Safety yellow",(.95,.62,.025));red=mat("Signal red",(.7,.02,.02))
box("Dock foundation",(-1.5,0,.6),(3,3.8,1.2),concrete,.03)
box("Door header",(-2.8,0,4.4),(.35,3.8,.4),steel)
for y in [-1.65,1.65]:
 box("Door jamb",(-2.8,y,2.8),(.35,.3,3.2),steel)
 box("Rubber bumper",(.06,y*.7,1.03),(.22,.32,.48),black,.04)
 cyl("Bollard",(.3,y,.6),.10,1.2,yellow)
p=pivot("Leveler hinge",(-1.5,0,1.23))
box("Hinged deck",(.75,0,0),(1.5,2,.10),steel,parent=p)
for i in range(14):box("Deck traction rib",(.05+i*.105,0,.06),(.025,1.9,.015),steel,.003,p)
q=pivot("Lip hinge",(1.5,0,0));q.parent=p
box("Bridge lip",(.20,0,0),(.4,1.9,.06),steel,parent=q)
for y in [-1.4,1.4]:
 box("Wheel chock",(.9,y,.12),(.36,.25,.24),yellow,.03)
box("Signal housing",(-2.55,1.7,2.4),(.2,.25,.55),black)
for z,m in [(2.55,red),(2.3,mat("Signal green",(.02,.65,.1)) )]:cyl("Signal lens",(-2.43,1.7,z),.085,.045,m,(0,math.pi/2,0))
finish("loading-dock",6.5,(-1,0,2))
reset()
steel=mat("Brushed stainless steel",(.53,.56,.59),.85,.26);black=mat("Tire rubber",(.025,.025,.025),0,.85);red=mat("Valve red",(.75,.025,.015));white=mat("Reflective white",(.85,.85,.85))
box("Chassis",(0,0,.85),(10.2,1.5,.3),steel)
cyl("Tank shell",(0,0,2.35),1.05,9.3,steel,(0,math.pi/2,0))
for x in [-4.65,4.65]:
 bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,location=(x,0,2.35));o=bpy.context.object;o.name="Dished tank head";o.scale=(.48,1.05,1.05);o.data.materials.append(steel)
 for f in o.data.polygons:f.use_smooth=True
for x in [-3.6,0,3.6]:
 bpy.ops.mesh.primitive_torus_add(major_radius=1.055,minor_radius=.035,location=(x,0,2.35),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(steel)
 cyl("Manway neck",(x,0,3.43),.25,.12,steel);cyl("Manway lid",(x,0,3.53),.29,.08,steel)
 for i in range(8):cyl("Manway bolt",(x+.25*math.cos(i*math.pi/4),.25*math.sin(i*math.pi/4),3.59),.018,.04,steel)
for x in [-3.8,-2.5,-1.2]:
 for y in [-1.02,1.02]:
  cyl("Tire",(x,y,.52),.52,.36,black,(math.pi/2,0,0));cyl("Wheel hub",(x,y+math.copysign(.19,y),.52),.27,.05,steel,(math.pi/2,0,0))
for y in [-.35,.35]:
 rod("Access ladder rail",(-5.12,y,.95),(-5.12,y,3.55),.035,steel)
for i in range(9):rod("Ladder rung",(-5.12,-.35,1+i*.29),(-5.12,.35,1+i*.29),.025,steel)
for x in [-2,0,2]:
 rod("Discharge pipe",(x,0,1.35),(x,-1.18,1.1),.085,steel);cyl("Valve body",(x,-1.18,1.1),.14,.18,steel);box("Valve handle",(x,-1.18,1.27),(.34,.045,.045),red)
finish("tanker",13,(0,0,1.8))
reset()
red=mat("Extinguisher red",(.75,.015,.02),.2);black=mat("Hose rubber",(.02,.02,.02),0,.8);steel=mat("Valve brass",(.55,.35,.12),.8);white=mat("Label",(.9,.9,.85))
cyl("Pressure vessel",(0,0,.35),.145,.56,red)
for z in [.07,.63]:
 bpy.ops.mesh.primitive_uv_sphere_add(location=(0,0,z));o=bpy.context.object;o.scale=(.145,.145,.09);o.data.materials.append(red)
cyl("Valve neck",(0,0,.73),.055,.10,steel)
box("Fixed handle",(.06,0,.79),(.23,.045,.035),black)
p=pivot("Squeeze lever",(0,0,.81));box("Lever",(.09,0,.035),(.24,.045,.025),black,parent=p)
curve=bpy.data.curves.new("Hose","CURVE");curve.dimensions="3D";curve.bevel_depth=.018;s=curve.splines.new("BEZIER");s.bezier_points.add(3)
for bp,co in zip(s.bezier_points,[(0,.04,.76),(-.25,.03,.72),(-.24,.02,.3),(-.16,0,.18)]):bp.co=co;bp.handle_left_type=bp.handle_right_type="AUTO"
o=bpy.data.objects.new("Flexible hose",curve);bpy.context.collection.objects.link(o);o.data.materials.append(black)
box("Instruction label",(0,-.142,.36),(.15,.012,.22),white,.003)
finish("extinguisher",1.25,(0,0,.4))
