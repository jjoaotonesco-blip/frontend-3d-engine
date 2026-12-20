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
def ell(n,p,d,m,parent=None):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=p);o=bpy.context.object;o.name=n;o.scale=tuple(v/2 for v in d);o.data.materials.append(m)
 for f in o.data.polygons:f.use_smooth=True
 if parent:o.parent=parent
 return o
reset()
navy=mat("Workwear navy",(.035,.07,.12),0,.85);hi=mat("High visibility yellow",(.78,.92,.035),0,.75);reflect=mat("Reflective bands",(.65,.68,.7),.3);skin=mat("Skin",(.48,.29,.19),0,.7);black=mat("Safety boots",(.035,.035,.035),0,.85);white=mat("Helmet",(.9,.9,.86))
box("Tailored high visibility vest",(0,0,1.32),(.28,.43,.48),hi,.10)
ell("Shoulder silhouette",(0,0,1.49),(.29,.49,.20),navy)
for y in [-.14,.14]:box("Vertical reflective strip",(.145,y,1.35),(.012,.045,.36),reflect,.004)
box("Vest zipper",(.15,0,1.32),(.012,.018,.38),black,.003)
ell("Pelvis",(0,0,.99),(.28,.39,.27),navy)
for z in [1.12,1.22]:box("Reflective waist band",(0,0,z),(.28,.43,.045),reflect,.018)
ell("Neck",(0,0,1.61),(.12,.13,.15),skin)
ell("Head",(0,0,1.75),(.19,.17,.24),skin)
ell("Nose",(.098,0,1.75),(.055,.042,.065),skin)
for y in [-.087,.087]:ell("Ear",(0,y,1.75),(.055,.035,.075),skin)
for y in [-.045,.045]:ell("Eye",(.087,y,1.78),(.014,.025,.014),black)
ell("Helmet crown",(0,0,1.85),(.25,.23,.17),white)
ell("Helmet brim",(.035,0,1.81),(.31,.25,.035),white)
for side in [-1,1]:
 y=side*.25
 p=pivot("Shoulder "+str(side),(0,y,1.48));ell("Upper arm",(0,0,-.15),(.13,.14,.32),navy,p)
 q=pivot("Elbow "+str(side),(0,0,-.30));q.parent=p;ell("Forearm",(0,0,-.13),(.11,.12,.28),navy,q);ell("Glove",(0,0,-.29),(.10,.09,.16),black,q)
 p=pivot("Hip "+str(side),(0,side*.11,.98));ell("Thigh",(0,0,-.22),(.19,.19,.46),navy,p)
 q=pivot("Knee "+str(side),(0,0,-.44));q.parent=p;ell("Shin",(0,0,-.22),(.14,.15,.46),navy,q);box("Safety boot",(.055,0,-.48),(.27,.16,.13),black,.035,q)
finish("ppe-worker",2.5,(0,0,.95))
reset()
fabric=mat("Seat fabric",(.08,.10,.13),0,.95);plastic=mat("Dashboard polymer",(.06,.065,.07),0,.6);steel=mat("Steel",(.3,.32,.35),.8);glass=mat("Display",(.12,.22,.29),.3,.15)
box("Cab floor",(0,0,.08),(2.2,2.1,.16),plastic)
box("Seat suspension",(-.4,.48,.35),(.48,.48,.4),steel,.05)
p=pivot("Seat slide",(-.4,.48,.6))
box("Seat cushion",(0,0,0),(.58,.55,.18),fabric,.08,p)
q=pivot("Backrest hinge",(-.25,0,.04));q.parent=p
box("Seat back",(-.04,0,.38),(.18,.55,.76),fabric,.07,q)
box("Head restraint",(-.04,0,.85),(.16,.3,.2),fabric,.06,q)
box("Dashboard",(.78,0,1.03),(.55,2.0,.38),plastic,.12)
box("Instrument cluster",(.46,.48,1.19),(.12,.42,.18),glass,.02)
bpy.ops.mesh.primitive_torus_add(major_radius=.23,minor_radius=.025,location=(.31,.48,1.05),rotation=(0,.6,0));bpy.context.object.name="Steering wheel";bpy.context.object.data.materials.append(plastic)
for y in [.34,.59]:box("Pedal",(.55,y,.22),(.18,.11,.045),steel,.008)
box("Tachograph unit",(.47,-.25,1.15),(.12,.35,.13),plastic,.01)
box("Tachograph display",(.40,-.25,1.17),(.012,.22,.05),glass,.002)
box("Dashboard lower fascia",(.72,0,.79),(.34,1.94,.18),plastic,.045)
for y in [-.65,-.48,.76]:
 box("Air vent",(.48,y,1.16),(.025,.15,.085),steel,.008)
 for z in [1.135,1.155,1.175]:box("Vent slat",(.46,y,z),(.018,.13,.008),plastic,.002)
for y in [-.15,.15]:box("Seat guide rail",(-.4,.48+y,.44),(.65,.045,.045),steel,.006)
for y in [-.24,.24]:box("Seat side bolster",(.02,y,.09),(.48,.10,.12),fabric,.045,p)
finish("driver-station",3.3,(0,0,.75))
