"""SST cargo handling hero prop, Blender 4.5 CPU. Original procedural geometry.
A loaded EUR pallet, film-wrapped cartons, 2 tensioned straps with ratchets,
steel floor anchors, corner protectors, and an articulated restraint demonstrator.
This is training illustration, not an engineering calculation or certified load-securing plan.
"""
import argparse, math
from pathlib import Path
import bpy
from mathutils import Vector

def material(name, rgb, metallic=0, rough=.55, transmission=0):
    m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*rgb,1)
    p.inputs["Metallic"].default_value=metallic
    p.inputs["Roughness"].default_value=rough
    p.inputs["Transmission Weight"].default_value=transmission
    return m

def block(name,at,dims,mat,bevel=.012):
    bpy.ops.mesh.primitive_cube_add(size=1,location=at)
    o=bpy.context.object;o.name=name;o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(mat)
    if bevel:
        b=o.modifiers.new("manufactured edge", "BEVEL")
        b.width=min(bevel,min(dims)*.3);b.segments=3
        o.modifiers.new("weighted shading","WEIGHTED_NORMAL")
    return o

def cylinder(name, at, radius, depth, mat, vertices=32, rotation=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=radius,depth=depth,location=at,rotation=rotation)
    o=bpy.context.object;o.name=name;o.data.materials.append(mat)
    b=o.modifiers.new("edge machining","BEVEL");b.width=.006;b.segments=2
    o.modifiers.new("weighted shading","WEIGHTED_NORMAL")
    return o

def path(name, pts, mat, width=.018, cyclic=False):
    c=bpy.data.curves.new(name,"CURVE");c.dimensions="3D";c.resolution_u=18
    c.bevel_depth=width;c.bevel_resolution=3
    sp=c.splines.new("POLY");sp.points.add(len(pts)-1)
    for p,co in zip(sp.points,pts):p.co=(*co,1)
    sp.use_cyclic_u=cyclic
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o)
    o.data.materials.append(mat);return o

def parent_set(child,parent):
    child.parent=parent
    child.matrix_parent_inverse=parent.matrix_world.inverted()
    return child

def empty(name,at=(0,0,0)):
    o=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(o);o.location=at
    return o

def scene(revision):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    timber=material("pallet heat-treated spruce",(.38,.23,.115),rough=.78)
    timber_end=material("timber endgrain",(.26,.16,.08),rough=.82)
    nail=material("nail heads galvanised",(.38,.39,.39),.72,.38)
    box_a=material("kraft board warm",(.62,.38,.20),rough=.85)
    box_b=material("kraft board cooler",(.52,.36,.25),rough=.81)
    paper=material("ink labels",(.91,.87,.75),rough=.89)
    printed=material("black identification ink",(.055,.058,.055),rough=.92)
    tape=material("packing tape amber",(.63,.42,.18),rough=.28)
    steel=material("load bay zinc steel",(.44,.49,.50),.72,.3)
    black=material("rubber anti-slip mat",(.045,.050,.051),rough=.94)
    strap=material("woven high visibility orange strap",(.98,.205,.036),rough=.66)
    guard=material("moulded corner protector",(.13,.21,.23),rough=.66)
    casing=material("ratchet steel housing",(.65,.68,.67),.85,.22)
    grip=material("ratchet handle rubber",(.09,.105,.1),rough=.84)
    wrap=material("clear polymer film",(.69,.77,.78),rough=.15,transmission=.73)
    floor=material("aluminium loading bed",(.26,.30,.31),.65,.43)
    accent=material("safety line yellow",(.94,.46,.045),rough=.4)

    # Floor bed establishes contact and provides proper anchor location.
    block("aluminium load deck",(0,0,-.085),(2.05,1.66,.155),floor,.024)
    for x in [-.91,-.73,-.55,-.37,-.19,0,.19,.37,.55,.73,.91]:
        block("anti-slip tread corrugation",(x,0,-.004),(.015,1.54,.007),steel,.002)
    block("rubber friction mat",(0,0,.015),(1.37,1.17,.026),black,.009)
    for side in (-1,1):
        block("load deck outer extrusion",(0,side*.80,-.006),(2.04,.055,.084),steel,.008)
        for x in (-.68,0,.68):
            cylinder("lashing point welded eye",(x,side*.72,.055),.078,.016,steel,48)
            bpy.ops.mesh.primitive_torus_add(major_segments=40,minor_segments=12,
                major_radius=.049,minor_radius=.012,location=(x,side*.72,.08))
            bpy.context.object.name="forged lashing eye";bpy.context.object.data.materials.append(casing)

    # EUR style 1200 x 800 mm pallet: precise board arrangement + fork openings.
    pallet=empty("PALLET_1200_800")
    z0=.037
    for y in (-.33,.33):
        parent_set(block("bottom longitudinal foot",(0,y,z0+.033),(1.18,.115,.066),timber,.004),pallet)
    for x in (-.49,0,.49):
        for y in (-.32,0,.32):
            parent_set(block("solid 9 block pallet support",(x,y,z0+.103),(.16,.17,.14),timber_end,.006),pallet)
    for x in (-.50,0,.50):
        parent_set(block("transverse bearer", (x,0,z0+.18),(.135,.79,.028),timber,.004),pallet)
    for y in (-.35,-.18,0,.18,.35):
        board=block("five top deck boards",(0,y,z0+.225),(1.18,.135,.034),timber,.004)
        parent_set(board,pallet)
        for x in (-.52,0,.52):
            for dx in (-.016,.016):
                parent_set(cylinder("recessed pallet nail",(x+dx,y,z0+.243),.006,.002,nail,12),pallet)

    # Stacked interlocking cartons; distinct lines and embossed tape seams, not one block.
    loaded=empty("LOAD_ALL_BOXES")
    for layer in range(3):
        for row in range(2):
            for col in range(3):
                x=-.385+col*.385+(0.0 if layer%2==0 else .015)
                y=(-.19 if row==0 else .19)
                z=.303+layer*.327+.161
                w=.368;d=.356;h=.31
                o=block("sealed corrugated carton_L%d_R%d_C%d"%(layer,row,col),
                    (x,y,z),(w,d,h),box_a if (row+col+layer)%2 else box_b,.01)
                parent_set(o,loaded)
                for side in (-1,1):
                    parent_set(block("carton horizontal seam",(x,y+side*(d/2+.001),z+.115),
                        (w*.89,.002,.006),timber_end,.001),loaded)
                parent_set(block("packing tape top",(x,y,z+h/2+.002),(.065,d*.93,.004),tape,.002),loaded)
                if revision>=2:
                    parent_set(block("traceability label",(x,y-d/2-.002,z+.013),(.17,.004,.094),paper,.001),loaded)
                    for i in range(8):
                        xx=x-.067+i*.016
                        parent_set(block("barcode line",(xx,y-d/2-.005,z+.018),(.002+(i%3)*.001,.002,.043),printed,0),loaded)
                if revision>=3:
                    # Edge flute and scoring lines as small, deliberate manufacturing details.
                    for zz in (z-.142,z+.141):
                        parent_set(block("carton scored edge",(x+w/2+.001,y,zz),(.001,d*.87,.002),timber_end,0),loaded)

    # The translucent wrap is separately addressable and can be faded in the viewer.
    if revision>=2:
        if revision>=4:
            # Visual QA: full transmissive cube in r02/r03 hid carton printing.
            # Replace with film overlap seams + narrow edge strips: keeps cargo legible.
            for x in (-.585,.585):
                for y in (-.389,.389):
                    block("STRETCH_WRAP_CLEAR_CORNER_STRIP",(x,y,.825),(.014,.014,.99),wrap,.005)
            for z in (.47,.63,.79,.95,1.11,1.26):
                path("stretch film fine circumferential seam",[
                    (-.587,-.389,z),(.587,-.389,z),(.587,.389,z),
                    (-.587,.389,z),(-.587,-.389,z)],wrap,.0015)
        else:
            film=block("STRETCH_WRAP_FADE_IN",(0,0,.83),(1.178,.777,1.00),wrap,.022)
            film.hide_render=False
            film.display_type="TEXTURED"
            for z in (.47,.63,.79,.95,1.11):
                path("stretch film overlapping seam",[
                    (-.587,-.389,z),(.587,-.389,z),(.587,.389,z),
                    (-.587,.389,z),(-.587,-.389,z)],wrap,.0025)

    # Two crosswise over-the-top restraints. Separate parts support sequential reveal.
    # Belt anchors are schematic only: no inferred safe capacity or load-angle claim.
    for idx,x in enumerate((-.38,.38)):
        root=empty("STRAP_%d_TENSION_SEQUENCE"%(idx+1))
        ztop=1.285
        p=[(x,-.73,.11),(x,-.60,.38),(x,-.413,1.30),
           (x,-.34,ztop),(x,.34,ztop),(x,.413,1.30),
           (x,.60,.38),(x,.73,.11)]
        for a,b in zip(p,p[1:]):
            # Flattened strap webbing, using a quad surface rather than thick cylinder.
            dy=b[1]-a[1];dz=b[2]-a[2]
            length=math.hypot(dy,dz)
            o=block("woven webbing segment",(x,(a[1]+b[1])/2,(a[2]+b[2])/2),(.054,length,.007),strap,.003)
            o.rotation_euler[0]=math.atan2(dz,dy)
            parent_set(o,root)
        for yy in (-.35,.35):
            g=block("edge load protector",(x,yy,ztop+.022),(.096,.12,.038),guard,.008)
            parent_set(g,root)
            parent_set(block("protector raised rib",(x,yy,ztop+.045),(.073,.095,.006),steel,.003),root)
        for side in (-1,1):
            yy=side*.70
            parent_set(block("flat metal belt hook",(x,yy,.13),(.092,.082,.018),steel,.009),root)
            if revision>=2:
                for off in (-.023,.023):
                    parent_set(block("strap edge sewn piping",(x+off,side*.55,.66),(.003,.04,.055),strap,.001),root)
        # ratchet mechanism: dual cheeks, spindle, drive gear, teeth, lever and grip.
        y=-.565
        parent_set(block("ratchet steel base",(x,y,.45),(.105,.22,.025),casing,.011),root)
        for xx in (x-.052,x+.052):
            parent_set(block("stamped ratchet side cheek",(xx,y,.475),(.013,.19,.069),casing,.006),root)
        parent_set(cylinder("ratchet steel spindle",(x,y,.49),.029,.11,steel,24,rotation=(0,math.pi/2,0)),root)
        for xx in (x-.064,x+.064):
            parent_set(cylinder("ratchet toothed gear",(xx,y,.49),.042,.012,casing,16,rotation=(0,math.pi/2,0)),root)
        lever=empty("RATCHET_LEVER_%d_ANIMATE"%(idx+1),(x,y,.49))
        parent_set(lever,root)
        parent_set(block("ratchet pivoting handle",(x,y-.125,.52),(.087,.245,.023),casing,.009),lever)
        parent_set(block("ratchet ergonomic grip",(x,y-.235,.53),(.105,.086,.036),grip,.014),lever)
        lever.rotation_euler[0]=math.radians(13)
        lever.keyframe_insert(data_path="rotation_euler",frame=1)
        lever.rotation_euler[0]=math.radians(-38)
        lever.keyframe_insert(data_path="rotation_euler",frame=36)
        lever.rotation_euler[0]=math.radians(13)
        lever.keyframe_insert(data_path="rotation_euler",frame=72)
        if revision>=3:
            for i in range(5):
                parent_set(block("woven load strap rib",(x,-.07+i*.04,ztop+.006),
                    (.049,.004,.002),accent,.001),root)
    # Detachable warning demonstration: pallet + load animate a small offset; NOT a physical simulation.
    loaded.location=(0,0,0);loaded.keyframe_insert(data_path="location",frame=1)
    loaded.location=(0,.08,0);loaded.keyframe_insert(data_path="location",frame=72)
    loaded.location=(0,0,0);loaded.keyframe_insert(data_path="location",frame=96)

    return {"objects":len(bpy.data.objects),"load":loaded.name}

def produce(out,rev,samples,width):
    p=Path(out);p.mkdir(parents=True,exist_ok=True)
    bpy.context.scene.frame_start=1;bpy.context.scene.frame_end=96
    bpy.context.scene.frame_set(1)
    # Save native source WITHOUT studio floor as an editable object scene.
    bpy.ops.wm.save_as_mainfile(filepath=str((p/"secured-load.blend").resolve()))
    bpy.ops.export_scene.gltf(filepath=str((p/"secured-load.glb").resolve()),
        export_format="GLB",export_animations=True,export_yup=True)
    floor_mat=material("photo studio graphite",(.125,.145,.16),rough=.88)
    block("studio cyc floor",(0,0,-.195),(80,80,.11),floor_mat,.025)
    world=bpy.data.worlds.new("photo studio world");world.use_nodes=True
    bpy.context.scene.world=world
    world.node_tree.nodes["Background"].inputs["Color"].default_value=(.19,.21,.23,1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value=.7
    for pos,power,size in [((-3,-4,8),850,5),((4,2,7),700,4),((1,-5,4),400,3)]:
        bpy.ops.object.light_add(type="AREA",location=pos)
        l=bpy.context.object;l.data.energy=power;l.data.size=size
        l.rotation_euler=(Vector((0,0,.7))-l.location).to_track_quat("-Z","Y").to_euler()
    bpy.ops.object.camera_add()
    cam=bpy.context.object;bpy.context.scene.camera=cam
    cam.data.type="ORTHO";cam.data.ortho_scale=3.35
    sc=bpy.context.scene;sc.render.engine="CYCLES";sc.cycles.samples=samples
    sc.cycles.use_denoising=True
    sc.render.resolution_x=width;sc.render.resolution_y=int(width*9/16)
    sc.render.resolution_percentage=100
    sc.render.image_settings.file_format="PNG"
    for label,pos in {
        "hero":(2.7,-3.3,2.7),
        "front":(0,-4,1.5),
        "side":(4,0,1.65),
        "top":(1,-1,6),
    }.items():
        cam.location=pos
        cam.rotation_euler=(Vector((0,0,.70))-cam.location).to_track_quat("-Z","Y").to_euler()
        sc.render.filepath=str((p/(label+".png")).resolve())
        bpy.ops.render.render(write_still=True)
    print("SST_ASSETS",str(p.resolve()))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",default="output/load")
    ap.add_argument("--revision",type=int,choices=(1,2,3,4),default=4)
    ap.add_argument("--samples",type=int,default=16)
    ap.add_argument("--resolution",type=int,default=960)
    args=ap.parse_args()
    print("SCENE",scene(args.revision))
    produce(args.out,args.revision,args.samples,args.resolution)
