"""Deterministic, irregular pancake meshes and physical plate geometry."""
import bpy, math, random
from mathutils import Vector

def assign(obj, name, material):
    obj.name = name
    obj.data.materials.append(material)
    for face in obj.data.polygons: face.use_smooth = True
    return obj

def pancake(name, index, materials, seed=90):
    rng = random.Random(seed + index * 149)
    vertices = []
    faces = []
    radial = 120
    rings = 10
    thickness = 0.195 + 0.012 * rng.random()
    z = 0.21 + index * 0.315
    angular = [1 + .023*math.sin(3*t*2*math.pi/radial + index) + .014*math.sin(7*t*2*math.pi/radial+1.4*index) + rng.uniform(-.015,.015) for t in range(radial)]
    # Top and bottom surfaces are joined into a closed manifold.
    for side in (-1, 1):
        for ring in range(rings+1):
            t = ring / rings
            for j in range(radial):
                a = 2*math.pi*j/radial
                rx = (1.94 - index*.022) * t * angular[j]
                ry = (1.79 - index*.015) * t * angular[j]
                wav = .018*math.sin(a*7 + ring*1.7 + index)
                border_dome = 0.034 * (1-t*t)
                zz = z + side * (.5*thickness*(.91+.09*t) + border_dome*(1 if side==1 else 0)) + .005*math.sin(a*13+t*15+index)
                vertices.append((rx*math.cos(a),ry*math.sin(a),zz + wav*.22))
    side_size=(rings+1)*radial
    for side in (0,1):
        off=side*side_size
        for ring in range(rings):
            for j in range(radial):
                n=(j+1)%radial
                ids=(off+ring*radial+j,off+ring*radial+n,off+(ring+1)*radial+n,off+(ring+1)*radial+j)
                faces.append(ids if side else tuple(reversed(ids)))
    for j in range(radial):
        n=(j+1)%radial
        a=rings*radial+j
        b=rings*radial+n
        faces.append((a,b,side_size+b,side_size+a))
    mesh=bpy.data.meshes.new(name+"_mesh")
    mesh.from_pydata(vertices,[],faces)
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(materials["edge"])
    obj.data.materials.append(materials["top"])
    for polygon in mesh.polygons:
        polygon.use_smooth=True
        if polygon.index >= rings*radial and polygon.index < 2*rings*radial: polygon.material_index=1
    bevel=obj.modifiers.new("soft baked profile","BEVEL")
    bevel.width=.025
    bevel.segments=2
    obj.modifiers.new("weighted shading","WEIGHTED_NORMAL")
    return obj

def cylinder(name,radius,depth,z,material):
    bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=radius,depth=depth,location=(0,0,z))
    o=assign(bpy.context.object,name,material)
    bevel=o.modifiers.new("smooth ceramic edge","BEVEL")
    bevel.width=.07
    bevel.segments=4
    o.modifiers.new("weighted normals","WEIGHTED_NORMAL")
    return o

def setup_food(mats):
    cylinder("cream ceramic plate",2.5,.16,.03,mats["plate"])
    for i in range(5):pancake("pancake_%02d"%(i+1),i,mats)
    cylinder("dark wooden tabletop",25,.2,-.20,mats["wood"])

def drop(name,loc,scale,material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=loc)
    ob=assign(bpy.context.object,name,material)
    ob.scale=scale
    return ob

def add_syrup(mats):
    drop("pooled golden syrup",(.22,-.06,1.675),(1.04,.98,.054),mats["syrup"])
    for k in range(10):
        a=k*2*math.pi/10
        radius=(.85+.22*(1+math.sin(k*2.7))*.5)
        x=radius*math.cos(a)+.2
        y=.86*math.sin(a)
        length=.12+.34*(1+math.sin(k*2.8))*.5
        drop("glossy hanging syrup_%02d"%k,(x,y,1.61-length*.4),(.07,.08,length*.6),mats["syrup"])
    drop("small melted butter",(-.36,-.19,1.69),(.25,.22,.11),mats["butter"])
