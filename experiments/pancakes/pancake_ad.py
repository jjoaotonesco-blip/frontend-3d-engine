import bpy, math, os, random
from mathutils import Vector
from math import sin, cos, pi
random.seed(14)
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 12
scene.render.resolution_x = 640
scene.render.resolution_y = 360
scene.render.resolution_percentage = 100
scene.render.film_transparent = False
scene.view_settings.view_transform = "AgX"
FPS, N = 12, 240
scene.render.fps = FPS
scene.frame_start, scene.frame_end = 1, N

def mat(name, color, rough=.45, transmission=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Transmission Weight"].default_value = transmission
    if transmission: b.inputs["IOR"].default_value = 1.48
    return m

edge = mat("toasted pancake edge", (.49, .195, .054), .8)
top = mat("golden pancake top", (.76, .39, .13), .8)
syrup = mat("translucent amber honey", (.68, .21, .012), .17, .32)
glint = mat("bright amber honey", (.96, .5, .055), .21, .18)
plate = mat("warm ivory plate", (.86, .82, .72), .21)
wood = mat("dark oak", (.14, .075, .038), .48)
butter = mat("butter", (.94, .69, .21), .34)
backdrop = mat("warm brown backdrop", (.135, .062, .032), .86)

def sphere(name, loc, scale, material, seg=32, rings=12):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, location=loc)
    ob = bpy.context.object
    ob.name = name
    ob.scale = scale
    ob.data.materials.append(material)
    for p in ob.data.polygons: p.use_smooth = True
    return ob

def cyl(name, loc, radius, depth, material, vertices=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    ob = bpy.context.object
    ob.name = name
    ob.data.materials.append(material)
    bevel = ob.modifiers.new("rounded edges", "BEVEL")
    bevel.width = .05
    bevel.segments = 3
    ob.modifiers.new("weighted normals", "WEIGHTED_NORMAL")
    return ob

def strand(name, coords, radius, material):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(coords)-1)
    for p, xyz in zip(spline.points, coords): p.co = (*xyz, 1)
    ob = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(ob)
    ob.data.materials.append(material)
    return ob

cyl("oak tabletop", (0,0,-.17), 20, .2, wood)
cyl("ceramic serving plate", (0,0,.02), 2.75, .15, plate)
for i in range(5):
    z = .2+i*.32
    sphere("pancake body %d"%i, (0,0,z), (2.14-i*.025,1.98-i*.02,.25), edge)
    sphere("pancake top %d"%i, (0,0,z+.115), (2.05-i*.025,1.91-i*.02,.105), top)
    for j in range(20):
        theta = random.random()*2*pi
        rr = math.sqrt(random.random())*1.72
        x,y = rr*cos(theta),rr*sin(theta)
        size = random.uniform(.025,.075)
        sphere("toasted spot %d %d"%(i,j),(x,y,z+.218),(size*1.2,size,.008),edge,12,6)
cub = cyl("pat of butter",(-.25,-.1,1.87),.32,.16,butter,4)
cub.rotation_euler.z = .35
sphere("honey pool",(.22,.15,1.82),(1.43,1.3,.09),syrup)
for i in range(9):
    a=2*pi*i/9
    x,y=1.36*cos(a),1.26*sin(a)
    length=.28+.64*(.5+.5*sin(i*3.1))
    strand("honey edge drip %d"%i,[(x,y,1.79-t*length/24) for t in range(25)],.065,syrup)
for j in range(3):
    coords=[]
    for i in range(250):
        t=i/249
        z=4.8-2.94*t
        x=.22+.095*sin(t*3*pi+j*.5)*(1-t*.6)
        y=.12+.08*cos(t*2.7*pi+j*.45)*(1-t*.5)
        coords.append((x+j*.045,y+j*.02,z))
    ob=strand("falling honey %d"%j,coords,.11 if j==0 else .045,syrup if j==0 else glint)
    for frame,factor in [(1,0),(26,.15),(80,.62),(150,1),(240,1)]:
        ob.data.bevel_factor_end=factor
        ob.data.keyframe_insert(data_path="bevel_factor_end",frame=frame)
handle=cyl("wooden honey dipper",(.18,.12,5.08),.055,2.1,wood)
handle.rotation_euler=(.11,.12,.17)
for i in range(5):cyl("dipper groove %d"%i,(.18,.12,4.52+i*.12),.20,.065,wood)

world=scene.world or bpy.data.worlds.new("Studio ambience")
scene.world=world
world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(.24,.15,.1,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=.38
def light(name,location,power,color,size):
    data=bpy.data.lights.new(name,"AREA")
    data.energy=power
    data.color=color
    data.shape="DISK"
    data.size=size
    obj=bpy.data.objects.new(name,data)
    bpy.context.collection.objects.link(obj)
    obj.location=location
    obj.rotation_euler=(Vector((0,0,1.0))-obj.location).to_track_quat("-Z","Y").to_euler()
light("large softbox",(-4,-5,9),1150,(1,.82,.65),7)
light("warm rim",(4,1,7),850,(1,.7,.42),4)
light("front fill",(.3,-6,4),280,(1,.9,.8),5)
bpy.ops.object.camera_add(location=(6,-8,5.8))
cam=bpy.context.object
scene.camera=cam
cam.rotation_euler=(Vector((0,0,1.55))-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.type="ORTHO"
for f,loc,scale in [(1,(6,-8,6.1),8.5),(70,(5,-7,5.8),7.6),(150,(4.5,-6.8,5),6.75),(240,(5,-7.3,5.5),7.4)]:
    cam.location=loc
    cam.data.ortho_scale=scale
    cam.keyframe_insert("location",frame=f)
    cam.data.keyframe_insert("ortho_scale",frame=f)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"pancake_honey.blend"))
for f in (1,60,120,180,240):
    scene.frame_set(f)
    scene.render.filepath=os.path.join(OUT,"preview_%03d.png"%f)
    scene.render.image_settings.file_format="PNG"
    bpy.ops.render.render(write_still=True)
scene.cycles.samples=8
scene.render.resolution_x=480
scene.render.resolution_y=270
scene.render.image_settings.file_format="FFMPEG"
scene.render.ffmpeg.format="MPEG4"
scene.render.ffmpeg.codec="H264"
scene.render.ffmpeg.constant_rate_factor="MEDIUM"
scene.render.filepath=os.path.join(OUT,"pancake_honey_ad.mp4")
bpy.ops.render.render(animation=True)
print("RENDER_COMPLETE", os.listdir(OUT))
