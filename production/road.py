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
asphalt=mat("Asphalt",(.065,.07,.075),0,.95);white=mat("Road paint",(.9,.9,.85),0,.8);gray=mat("Concrete",(.38,.39,.4));orange=mat("Traffic orange",(.95,.18,.025));rubber=mat("Rubber",(.025,.025,.025))
box("Road surface",(0,0,-.08),(12,7,.16),asphalt)
for i in range(7):box("Crosswalk stripe",(0,-2.7+i*.9,.008),(2.8,.45,.016),white,.002)
for x in [-5,-3,3,5]:box("Lane marking",(x,0,.009),(1.2,.12,.018),white,.002)
for y in [-3.65,3.65]:box("Raised curb",(0,y,.09),(12,.3,.18),gray)
for x in [-2,2]:
 for y in [-3,3]:
  box("Cone base",(x,y,.04),(.38,.38,.08),rubber)
  bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=.16,radius2=.035,depth=.65,location=(x,y,.39));bpy.context.object.data.materials.append(orange)
  bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=.112,radius2=.087,depth=.13,location=(x,y,.38));bpy.context.object.data.materials.append(white)
finish("pedestrian-crossing",15,(0,0,0))
reset()
steel=mat("Zinc plated steel",(.5,.53,.55),.85);orange=mat("Polyester webbing",(.95,.26,.025),0,.9);black=mat("Grip rubber",(.035,.035,.035))
for y in [-.045,.045]:
 box("Ratchet side plate",(0,y,.05),(.23,.012,.09),steel,.008)
 cyl("Spool axle",(0,y,.055),.035,.018,steel,(math.pi/2,0,0))
 for i in range(16):
  a=i*math.tau/16;o=box("Ratchet tooth",(.038*math.cos(a),y,.055+.038*math.sin(a)),(.014,.02,.014),steel,.002);o.rotation_euler.y=-a
cyl("Webbing spool",(0,0,.055),.026,.075,orange,(math.pi/2,0,0))
p=pivot("Ratchet handle hinge",(0,0,.055))
for y in [-.045,.045]:box("Handle arm",(.13,y,.04),(.26,.012,.035),steel,parent=p)
box("Handle grip",(.26,0,.04),(.06,.12,.035),black,.008,p)
box("Webbing long end",(-.65,0,.02),(1.1,.075,.005),orange,.001)
box("Webbing short end",(.49,0,.02),(.48,.075,.005),orange,.001)
for x in [-1.23,.76]:
 bpy.ops.mesh.primitive_torus_add(major_radius=.055,minor_radius=.009,location=(x,0,.03));bpy.context.object.data.materials.append(steel)
thread=mat("Webbing woven edge",(.55,.12,.012),0,.95)
label=mat("Identification label",(.06,.25,.65),0,.85)
for x,length in [(-.65,1.1),(.49,.48)]:
 for y in [-.033,.033]:box("Reinforced stitched edge",(x,y,.023),(length,.004,.002),thread,.0005)
 for i in range(12):box("Stitch", (x-length*.4+i*length*.8/11,.025,.024),(.012,.006,.001),thread,.0002)
box("Identification tag",(-.32,.045,.023),(.10,.055,.003),label,.001)
box("Release pawl",(0,0,.105),(.065,.078,.012),steel,.003)
finish("ratchet-strap",2.5,(-.2,0,.08))
reset()
steel=mat("Painted steel",(.12,.28,.46),.35);white=mat("Label paper",(.9,.9,.85));card=mat("Kraft cardboard",(.52,.32,.16),0,.9);tape=mat("Tape",(.72,.55,.3));dark=mat("Wet cardboard",(.20,.12,.055),0,.95)
for x in [-.55,.55]:
 cyl("Industrial drum",(x,0,.46),.29,.88,steel)
 for z in [.04,.29,.62,.88]:
  bpy.ops.mesh.primitive_torus_add(major_radius=.29,minor_radius=.014,location=(x,0,z));bpy.context.object.data.materials.append(steel)
 cyl("Bung cap",(x+.12,0,.91),.045,.025,steel)
 box("Product label",(x,-.285,.5),(.17,.015,.19),white,.003)
box("Damaged carton",(0,-.85,.27),(.65,.5,.54),card,.025)
box("Wet patch",(0,-1.105,.12),(.42,.008,.18),dark,.03)
for i in range(2):
 o=box("Open carton flap",(-.17+i*.34,-.85,.58),(.32,.5,.025),card,.006);o.rotation_euler.y=(-1 if i else 1)*.4
finish("cargo-hazards",3.1,(0,-.2,.45))
