"""Detailed original counterbalance forklift for SST instruction.
Illustrative CPU Blender mesh; separable animated mast carriage, lift forks,
steering wheel, protective overhead guard, non-brand hydraulic/mechanical parts.
Not an equipment-specific technical drawing or operating procedure.
"""
import argparse, math
from pathlib import Path
import bpy
from mathutils import Vector

def mat(name,c,metal=0,rough=.45):
    m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*c,1)
    bs=m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=(*c,1)
    bs.inputs["Metallic"].default_value=metal
    bs.inputs["Roughness"].default_value=rough
    return m

def cube(name,co,scale,material,bevel=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=co)
    o=bpy.context.object;o.name=name;o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(material)
    if bevel:
        b=o.modifiers.new("edge radius","BEVEL")
        b.width=min(bevel,min(scale)*.28);b.segments=3
        o.modifiers.new("weighted shading","WEIGHTED_NORMAL")
    return o

def cyl(name,pos,r,depth,ma,vertices=40,rotate=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=r,depth=depth,location=pos,rotation=rotate)
    o=bpy.context.object;o.name=name;o.data.materials.append(ma)
    b=o.modifiers.new("machined bevel","BEVEL");b.width=.009;b.segments=2
    o.modifiers.new("weighted shading","WEIGHTED_NORMAL")
    return o

def tube(name,points,material,r=.02):
    curve=bpy.data.curves.new(name,"CURVE");curve.dimensions="3D"
    curve.bevel_depth=r;curve.bevel_resolution=4
    s=curve.splines.new("POLY");s.points.add(len(points)-1)
    for p,xyz in zip(s.points,points):p.co=(*xyz,1)
    obj=bpy.data.objects.new(name,curve);bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material);return obj

def group(name,pos=(0,0,0)):
    a=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(a);a.location=pos;return a

def attach(o,root):
    o.parent=root;o.matrix_parent_inverse=root.matrix_world.inverted()
    return o

def wheel(x,y,r,tyre,steel,rev,steer=False):
    yy=y+(.16 if y>0 else -.16)
    cyl("industrial solid-rubber tyre",(x,y,r),r,.28,tyre,72,(math.pi/2,0,0))
    cyl("machined wheel insert",(x,yy,r),r*.57,.031,steel,48,(math.pi/2,0,0))
    cyl("wheel recessed hub",(x,yy+(.023 if y>0 else -.023),r),r*.20,.042,steel,32,(math.pi/2,0,0))
    for k in range(8):
        a=k*math.tau/8
        cyl("wheel bolt",(x+r*.41*math.cos(a),yy+(.045 if y>0 else -.045),r+r*.41*math.sin(a)),
            .020,.016,steel,12,(math.pi/2,0,0))
    if rev>=2:
        for i in range(14):
            a=math.tau*i/14
            xx=x+r*.94*math.cos(a);zz=r+r*.94*math.sin(a)
            block=cube("solid tyre traction lug",(xx,y,zz),(.075,.24,.046),tyre,.01)
            block.rotation_euler[1]=-a

def build(rev):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    orange=mat("industrial orange baked enamel",(.85,.21,.025),.22,.31)
    orange2=mat("orange access panel",(.65,.12,.02),.3,.35)
    shadow=mat("graphite powdercoat",(.075,.086,.084),.36,.42)
    steel=mat("satin zinc steel",(.42,.46,.47),.8,.27)
    polished=mat("hydraulic piston chrome",(.69,.73,.77),.9,.13)
    tyre=mat("solid industrial rubber",(.018,.021,.022),0,.87)
    safety=mat("industrial warning yellow",(.96,.57,.035),.12,.39)
    leather=mat("operator seat black leather",(.065,.067,.067),0,.78)
    glass=mat("work light lens",(.82,.88,.86),.2,.12)
    red=mat("rear brake lamp",(.71,.02,.02),0,.23)
    grip=mat("rubber anti-slip grips",(.095,.10,.10),0,.88)

    # Distinct swept body contours and articulated service panels.
    cube("heavy welded chassis",(-.42,0,.61),(2.62,1.31,.43),shadow,.09)
    cube("rear cast counterweight",(-1.35,0,.91),(.68,1.43,1.03),orange,.17)
    cube("rear sloped engine bonnet",(-.68,0,1.13),(1.39,1.24,.42),orange,.14)
    cube("service access hatch",(-.71,0,1.36),(.94,1.1,.035),orange2,.016)
    cube("front drive axle casing",(.62,0,.42),(.72,1.32,.19),steel,.05)
    cube("engine lower side panel",(-.63,0,.89),(1.15,1.36,.38),orange,.065)
    for side in (-1,1):
        y=side*.70
        cube("footstep anti-slip tread",(.18,y,.43),(.55,.28,.065),steel,.017)
        for i in range(6):
            cube("step anti-slip raised strip",(-.04+i*.082,y,.476),(.019,.22,.006),grip,.001)
        cube("rear lamp",( -1.66,side*.48,1.06),(.038,.20,.13),red,.015)
        cube("lower body side vent",(-.95,side*.694,1.08),(.44,.018,.19),shadow,.014)
        for i in range(5):
            cube("vent horizontal slat",(-1.1+i*.083,side*.712,1.08),(.018,.006,.17),steel,.005)
    for x,r in ((.67,.43),(-1.27,.30)):
        for y in (-.65,.65):wheel(x,y,r,tyre,steel,rev)

    # Protective overhead cage: angled uprights, roof, reinforcement and visible mesh.
    for side in (-1,1):
        y=side*.62
        tube("overhead protection front inclined post",[(.63,y,.82),(.61,y,1.50),(.46,y,2.38)],shadow,.067)
        tube("overhead protection rear post",[(-1.08,y,.87),(-1.13,y,2.36)],shadow,.067)
        tube("roof longitudinal bar",[(-1.13,y,2.36),(.46,y,2.38)],shadow,.063)
        for z in (1.21,1.74):
            tube("operator side guard bar",[(-1.09,y,z),(.58,y,z)],shadow,.019)
    for x in (-1.08,.46):
        tube("roof crossbeam",[(x,-.65,2.39),(x,.65,2.39)],shadow,.058)
    if rev>=2:
        for x in (-.8,-.4,0,.32):
            tube("roof steel protection grille",[(x,-.60,2.39),(x,.60,2.39)],steel,.018)
        for y in (-.36,0,.36):
            tube("roof longitudinal protection grille",[(-1.06,y,2.405),(.40,y,2.405)],steel,.012)

    if rev>=4:
        # Visual QA corrective pass: safety beacon, work lamps and visible cab details.
        cyl("amber hazard beacon base",(-1.06,0,2.44),.093,.055,shadow,32)
        cyl("amber hazard rotating lens",(-1.06,0,2.52),.079,.112,safety,32)
        for side in (-1,1):
            cube("front operator work floodlight",(.57,side*.54,2.27),(.10,.19,.12),glass,.024)
            cube("rear pedestrian warning light",(-1.15,side*.50,2.25),(.08,.14,.08),red,.017)
        cube("unbranded equipment identification plate",(-.80,-.721,.98),(.35,.008,.18),steel,.005)
        for i in range(5):
            cube("identification microline",(-.88,-.727,.92+i*.029),(.19,.004,.006),shadow,.001)

    # Operator controls, no figure (avoids suggesting unsafe seat/posture).
    cube("operator seat mounting pedestal",(-.60,0,1.0),(.38,.48,.36),shadow,.05)
    cube("moulded seat base",(-.72,0,1.27),(.63,.60,.16),leather,.07)
    cube("inclined seat backrest",(-1.01,0,1.62),(.16,.59,.65),leather,.065)
    cube("seat belt buckle",(-.58,.29,1.34),(.12,.06,.053),safety,.012)
    tube("steering column",[(.27,-.11,1.0),(.18,-.11,1.39)],steel,.039)
    cyl("steering wheel",(.16,-.11,1.45),.23,.036,grip,40)
    for ang in (0,math.tau/3,math.tau*2/3):
        tube("three spoke steering wheel",[(.16,-.11,1.47),
          (.16+.18*math.cos(ang),-.11+.18*math.sin(ang),1.47)],steel,.018)
    cube("dashboard instrument binnacle",(.37,0,1.21),(.28,.65,.16),shadow,.048)
    for i in range(3):
        cube("hydraulic function lever",(.53,-.24+i*.16,1.18),(.028,.028,.38),steel,.008)
        cyl("lever polymer grip",(.53,-.24+i*.16,1.37),.038,.052,grip,20)
    if rev>=3:
        for i in range(6):
            cube("dashboard instrument tick",( .515,-.20+i*.08,1.31),(.008,.025,.02),safety,.004)
        tube("seat belt",[(-1.01,.22,1.91),(-.74,-.08,1.30),(-.55,.28,1.36)],leather,.011)
        cube("operator manual holder",(-.90,-.62,1.11),(.34,.08,.28),shadow,.022)

    # Full lift mast, carriage assembly with independent forks and safety backrest.
    mast=group("MAST_PIVOT_TILT_ANIMATION",(1.04,0,.50))
    for side in (-1,1):
        y=side*.48
        attach(cube("external roll-formed U channel mast rail",(1.20,y,1.43),(.15,.16,2.82),shadow,.018),mast)
        attach(cube("internal sliding mast rail",(1.24,y,1.62),(.075,.08,2.58),steel,.008),mast)
        if rev>=2:
            for z in (.35,1.04,1.81,2.56):
                attach(cyl("guide roller bearing",(1.13,y,z),.075,.07,polished,30,(math.pi/2,0,0)),mast)
    attach(cube("mast lower crossmember",(1.21,0,.38),(.23,1.14,.12),shadow,.014),mast)
    attach(cube("mast overhead crossmember",(1.21,0,2.77),(.23,1.13,.14),shadow,.016),mast)
    if rev>=2:
        for z in (.57,2.52):
            attach(cube("mast intermediate braces",(1.19,0,z),(.10,1.07,.05),steel,.008),mast)
    attach(cyl("hydraulic central ram outer tube",(1.09,0,1.02),.080,1.24,shadow,40),mast)
    attach(cyl("hydraulic chrome extension piston",(1.09,0,1.81),.045,.92,polished,40),mast)
    if rev>=3:
        for side in (-1,1):
            tubeobj=tube("flexible hydraulic pressure pipe",[(.45,side*.36,.54),(.87,side*.38,.7),
              (1.08,side*.30,1.1),(1.08,side*.30,1.73)],grip,.024)
            attach(tubeobj,mast)
    carriage=group("CARRIAGE_LIFT_ANIMATION")
    attach(carriage,mast)
    attach(cube("fork carriage steel plate",(1.33,0,.75),(.14,1.09,.57),steel,.027),carriage)
    for z in (.61,.96):
        attach(cube("carriage sliding crossbar",(1.40,0,z),(.10,1.23,.065),shadow,.013),carriage)
    for side in (-1,1):
        y=side*.37
        attach(cube("fork vertical heel",(1.51,y,.60),(.13,.135,.48),shadow,.025),carriage)
        attach(cube("forged horizontal fork blade",(1.99,y,.38),(1.09,.135,.074),steel,.018),carriage)
        attach(cube("fork blade tapered nose",(2.52,y,.375),(.17,.13,.048),steel,.016),carriage)
        for z in (1.18,1.42,1.66,1.90):
            attach(cube("load backrest frame upright",(1.45,side*.53,z),(.055,.058,.24),shadow,.008),carriage)
    for z in (1.15,1.98):
        attach(cube("backrest reinforced horizontal rail",(1.45,0,z),(.068,1.13,.064),shadow,.012),carriage)
    # Keyframed lifted carriage and tilting mast in native .blend and glb animations.
    mast.rotation_euler[1]=math.radians(1)
    mast.keyframe_insert(data_path="rotation_euler",frame=1)
    mast.rotation_euler[1]=math.radians(-5)
    mast.keyframe_insert(data_path="rotation_euler",frame=80)
    carriage.location=(0,0,0);carriage.keyframe_insert(data_path="location",frame=1)
    carriage.location=(0,0,.54);carriage.keyframe_insert(data_path="location",frame=60)
    carriage.location=(0,0,.54);carriage.keyframe_insert(data_path="location",frame=92)
    return len(bpy.data.objects)

def output(path,samples,res):
    p=Path(path);p.mkdir(parents=True,exist_ok=True)
    sc=bpy.context.scene;sc.frame_start=1;sc.frame_end=92;sc.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str((p/"forklift.blend").resolve()))
    bpy.ops.export_scene.gltf(filepath=str((p/"forklift.glb").resolve()),
        export_format="GLB",export_animations=True)
    cube("background ground",(0,0,-.08),(90,90,.12),mat("backdrop",(.18,.19,.19)),0)
    world=bpy.data.worlds.new("studio");world.use_nodes=True;sc.world=world
    world.node_tree.nodes["Background"].inputs["Strength"].default_value=.65
    for pos,power,size in [((-4,-5,9),1200,6),((4,5,7),1100,5),((4,-5,4),550,4)]:
        bpy.ops.object.light_add(type="AREA",location=pos)
        l=bpy.context.object;l.data.energy=power;l.data.size=size
        l.rotation_euler=(Vector((0,0,1.3))-l.location).to_track_quat("-Z","Y").to_euler()
    bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam
    cam.data.type="ORTHO";cam.data.ortho_scale=6.1
    sc.render.engine="CYCLES";sc.cycles.samples=samples;sc.cycles.use_denoising=True
    sc.render.resolution_x=res;sc.render.resolution_y=int(res*9/16)
    sc.render.resolution_percentage=100
    for name,pos in {"hero":(5,-6,4),"front":(8,0,2.3),"side":(0,-8,2.9),"rear":(-8,0,2.4)}.items():
        cam.data.ortho_scale=6.75 if name in ("front","rear") else 6.1
        cam.location=pos;cam.rotation_euler=(Vector((.35,0,1.33))-cam.location).to_track_quat("-Z","Y").to_euler()
        sc.render.filepath=str((p/(name+".png")).resolve());bpy.ops.render.render(write_still=True)
    print("FORKLIFT_ASSETS",str(p.resolve()))

if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--out",default="output/forklift")
    a.add_argument("--revision",type=int,choices=(1,2,3,4),default=4)
    a.add_argument("--samples",type=int,default=12)
    a.add_argument("--resolution",type=int,default=960)
    args=a.parse_args();print("FORKLIFT_PARTS",build(args.revision));output(args.out,args.samples,args.resolution)
