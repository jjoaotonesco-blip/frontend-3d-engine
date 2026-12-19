import bpy, math, os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
os.makedirs("output",exist_ok=True)
def mat(n,c,m=0,r=.35):
 a=bpy.data.materials.new(n);a.use_nodes=True;p=a.node_tree.nodes.get("Principled BSDF");p.inputs["Base Color"].default_value=(*c,1);p.inputs["Metallic"].default_value=m;p.inputs["Roughness"].default_value=r;return a
white=mat("Pearl paint",(.82,.85,.87),.35); black=mat("Rubber",(.025,.027,.03),0,.8); steel=mat("Steel",(.35,.38,.42),.8); glass=mat("Tinted glazing",(.035,.075,.095),.35,.15); red=mat("Tail lamps",(.65,.015,.01)); amber=mat("Amber reflectors",(.95,.3,.015))
def box(n,p,d,m,b=.04,parent=None):
 bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=bpy.context.object;o.name=n;o.dimensions=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
 if b: q=o.modifiers.new("Edge radii","BEVEL");q.width=b;q.segments=3;o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
 if parent:o.parent=parent
 return o
def empty(n,p):
 o=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(o);o.location=p;return o
def cyl(n,p,r,depth,m):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=depth,location=p,rotation=(math.pi/2,0,0));o=bpy.context.object;o.name=n;o.data.materials.append(m);q=o.modifiers.new("Rounded edge","BEVEL");q.width=.025;q.segments=3
 for f in o.data.polygons:f.use_smooth=True
 return o
box("Tractor frame",(5.4,0,.85),(5.5,.85,.35),steel)
box("Cab lower",(7,0,1.55),(2.6,2.48,1.15),white,.18)
box("Cab upper",(6.9,0,2.85),(2.45,2.45,1.75),white,.23)
box("Roof fairing",(6.55,0,3.8),(1.8,2.3,.35),white,.15)
box("Windshield",(8.12,0,2.95),(.08,2.12,.88),glass,.08)
for s in [-1,1]:
 box("Side glazing",(7.05,s*1.225,2.95),(1.45,.055,.78),glass,.06)
 box("Mirror arm",(7.8,s*1.38,2.8),(.15,.35,.08),steel)
 box("Mirror",(7.8,s*1.57,2.8),(.18,.15,.55),black)
 for z in [ .85,1.1]:box("Access step",(7.05,s*1.18,z),(.65,.28,.09),steel)
 box("Headlamp",(8.31,s*.88,1.28),(.08,.48,.28),white)
 box("Fuel tank",(5.1,s*.87,1.05),(1.4,.65,.65),steel,.14)
for i in range(7):box("Grille slat",(8.32,0,1.55+i*.105),(.08,1.55,.055),black,.015)
box("Front bumper",(8.27,0,.85),(.3,2.45,.35),black,.09)
box("Trailer floor",(-1.6,0,1.25),(13.1,2.55,.22),steel)
box("Trailer roof",(-1.6,0,3.96),(13.1,2.55,.12),white)
box("Front bulkhead",(4.9,0,2.6),(.12,2.55,2.7),white)
for s in [-1,1]:
 box("Side panel",(-1.6,s*1.22,2.6),(13.1,.10,2.65),white,.025)
 for i in range(14):box("Side rail rib",(-7.7+i*.92,s*1.28,1.38),(.07,.05,.22),steel,.01)
 for i in range(5):box("Side marker",(-7+i*2.7,s*1.29,1.2),(.15,.04,.07),amber,.01)
 box("Landing leg",(3.1,s*.75,.7),(.18,.18,1.15),steel)
 box("Landing foot",(3.1,s*.75,.12),(.42,.35,.09),steel)
for x in [7.05,4.35,-4.7,-6,-7.3]:
 for s in [-1,1]:
  y=s*1.05
  cyl("Tire",(x,y,.53),.53,.32,black);cyl("Rim",(x,y+s*.17,.53),.32,.07,steel)
  for k in range(8):
   a=k*math.tau/8;cyl("Wheel lug",(x+.19*math.cos(a),y+s*.215,.53+.19*math.sin(a)),.035,.035,black)
  for k in range(40):
   a=k*math.tau/40;o=box("Tread",(x+.524*math.cos(a),y,.53+.524*math.sin(a)),(.065,.30,.025),black,.005);o.rotation_euler.y=math.pi/2-a
for s in [-1,1]:
 h=empty("Door hinge "+str(s),(-8.16,s*1.23,1.4))
 box("Door leaf",(-.04,-s*.61,1.27),(.12,1.22,2.54),white,.025,h)
 for y in [-s*.3,-s*.95]:box("Lock rod",(-.13,y,1.27),(.045,.045,2.35),steel,.015,h)
 for z in [.2,1.25,2.35]:box("Hinge bracket",(-.12,0,z),(.18,.15,.13),steel,.015,h)
 box("Rear lamp",(-8.22,s*.92,.83),(.07,.35,.15),red)
box("Rear underrun bar",(-8.15,0,.55),(.22,2.4,.2),steel)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath("output/truck.blend"))
bpy.ops.export_scene.gltf(filepath=os.path.abspath("output/truck.glb"),export_format="GLB")
s=bpy.context.scene;s.render.engine="CYCLES";s.cycles.device="CPU";s.cycles.samples=32;s.cycles.use_denoising=True;s.render.resolution_x=1200;s.render.resolution_y=800;s.render.resolution_percentage=100;s.render.film_transparent=True
s.world=bpy.data.worlds.new("Studio");s.world.use_nodes=True
for pos,power,size in [((6,-10,12),3500,8),((-9,5,9),3000,7),((0,8,12),2500,8)]:
 bpy.ops.object.light_add(type="AREA",location=pos);o=bpy.context.object;o.data.energy=power;o.data.size=size;o.rotation_euler=(Vector((0,0,2))-o.location).to_track_quat("-Z","Y").to_euler()
bpy.ops.object.camera_add();c=bpy.context.object;s.camera=c;c.data.type="ORTHO";c.data.ortho_scale=19
for n,p in [("front",(24,0,5)),("side",(0,-25,5)),("rear",(-24,0,5)),("three-quarter",(20,-24,13))]:
 c.location=p;c.rotation_euler=(Vector((0,0,2))-c.location).to_track_quat("-Z","Y").to_euler();s.render.filepath=os.path.abspath("output/"+n+".png");bpy.ops.render.render(write_still=True)
