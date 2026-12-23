"""V4 procedural pancakes: uneven crumb geometry and tactile toasted rims."""
import bpy, math, random

def assign(obj, name, material):
    obj.name = name
    obj.data.materials.append(material)
    for face in obj.data.polygons:
        face.use_smooth = True
    return obj

def pancake(name, index, materials, seed=90):
    # A closed radial mesh with continuous smooth top -> edge -> bottom profile.
    # Unlike a bevelled cylinder, this has no periodic faceted or accordion rims.
    rng = random.Random(seed + index * 149)
    N = 192
    top_rings = 22
    z = .22 + index * .206 + .006 * math.sin(index * 2.71)
    rx = 1.84 - index * .019
    ry = 1.72 - index * .012
    phase = rng.random() * 6.28
    freckles = [(rng.uniform(-1.65,1.65), rng.uniform(-1.48,1.48), rng.uniform(.025,.075), rng.uniform(.005,.018)) for _ in range(165)]
    harmonic = [(rng.uniform(.004,.012),rng.randint(3,10),rng.random()*6.28) for _ in range(5)]
    def edge_radius(a):
        return 1.0 + .017*math.sin(3*a+phase) + .009*math.sin(7*a+.6*index) + sum(am*math.sin(k*a+ph) for am,k,ph in harmonic)
    vertices = [(0.0,0.0,z+.138)]
    ring_groups=[]
    # Top surface: raised but lightly uneven at centre, soft rounded edge.
    for i in range(1,top_rings+1):
        t=i/top_rings
        ring_groups.append(("top",t,z+.126 + .012*(1-t*t)-.053*(t**14)))
    # Gentle toroidal crumb edge: overhang is subtle, not a series of sharp facets.
    for radius,zoffset in [(1.007,.056),(1.016,.031),(1.021,.001),(1.018,-.028),(1.008,-.064),(.988,-.092)]:
        ring_groups.append(("edge",radius,z+zoffset))
    # Recede into slightly curved bottom.
    for i in range(top_rings-1,0,-1):
        t=i/top_rings
        ring_groups.append(("bottom",t,z-.116+.021*(t**10)))
    for kind,r,z0 in ring_groups:
        for j in range(N):
            a=2*math.pi*j/N
            q=edge_radius(a)
            if kind!="edge":
                q=1+(q-1)*r*r
            x=rx*r*q*math.cos(a)
            y=ry*r*q*math.sin(a)
            # Mesoscopic undulations and narrow edge pores survive silhouette views.
            large=.010*math.sin(a*7.0+index*1.3)+.007*math.sin(a*17.0-index*.9)
            fine=.0035*math.sin(a*43+index*2.7)+.002*math.sin(a*79-index*.8)
            radial=math.sin(14*x+8*y+index)*math.sin(10*y-5*x)*.004
            wave=(large+fine)*(r*r)+radial
            if kind=="top":
                # Real shallow depressions in the crust, limited to exposed face.
                if r > .08:
                    for px,py,pr,depth in freckles:
                        d2=(x-px)**2+(y-py)**2
                        if d2 < pr*pr*6:
                            wave-=depth*math.exp(-d2/(pr*pr))
                wave+=.007*math.sin(5.1*x+1.6*y+index*.8)*math.cos(3.9*y-1.2*x)
            elif kind=="edge":
                wave+=.006*math.sin(31*a+index)
            vertices.append((x,y,z0+wave))
    bottom_center=len(vertices)
    vertices.append((0.0,0.0,z-.116))
    faces=[]
    # Upper cap.
    for j in range(N):
        faces.append((0,1+j,1+(j+1)%N))
    # Rings: outward normals on the side, downwards on the bottom.
    for k in range(len(ring_groups)-1):
        left=1+k*N
        right=left+N
        for j in range(N):
            nxt=(j+1)%N
            faces.append((left+j,right+j,right+nxt,left+nxt))
    last=1+(len(ring_groups)-1)*N
    for j in range(N):
        faces.append((last+(j+1)%N,last+j,bottom_center))
    mesh=bpy.data.meshes.new(name+"_mesh")
    mesh.from_pydata(vertices,[],faces)
    mesh.update()
    ob=bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(ob)
    ob.data.materials.append(materials["edge"])
    ob.data.materials.append(materials["top"])
    # The entire top surface receives the browned pancake surface shader.
    for polygon in mesh.polygons:
        polygon.use_smooth=True
        if polygon.index < N*top_rings:
            polygon.material_index=1
    return ob

def cylinder(name,radius,depth,z,material):
    bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=radius,depth=depth,location=(0,0,z))
    o=assign(bpy.context.object,name,material)
    bevel=o.modifiers.new("smooth ceramic edge","BEVEL")
    bevel.width=.065
    bevel.segments=4
    o.modifiers.new("weighted normals","WEIGHTED_NORMAL")
    return o

def setup_food(mats):
    cylinder("cream ceramic plate",2.5,.16,.03,mats["plate"])
    for i in range(5):
        ob=pancake("pancake_%02d"%(i+1),i,mats)
        ob.location.x=.062*math.sin(1.7*i)
        ob.location.y=.065*math.cos(1.3*i)
        ob.rotation_euler.z=.037*math.sin(i*2.4)
    cylinder("dark wooden tabletop",25,.2,-.20,mats["wood"])

def drop(name,loc,scale,material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=80,ring_count=36,location=loc)
    ob=assign(bpy.context.object,name,material)
    ob.scale=scale
    return ob

def syrup_curve(name,points,radius,material):
    curve=bpy.data.curves.new(name,"CURVE")
    curve.dimensions="3D"
    curve.resolution_u=16
    curve.bevel_depth=radius
    curve.bevel_resolution=5
    spline=curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points)-1)
    for bez,xyz in zip(spline.bezier_points,points):
        bez.co=xyz
        bez.handle_left_type="AUTO"
        bez.handle_right_type="AUTO"
    obj=bpy.data.objects.new(name,curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(material)
    return obj

def add_syrup(mats):
    # Syrup sits in a small, irregular puddle rather than an opaque orange disk.
    ob=drop("small amber syrup pool",(.18,-.07,1.177),(.69,.61,.038),mats["syrup"])
    for v in ob.data.vertices:
        a=math.atan2(v.co.y,v.co.x)
        swell=1+.07*math.sin(5*a)+.035*math.sin(9*a+1.6)
        v.co.x*=swell
        v.co.y*=swell
    syrup_curve("wet syrup ribbon on pancake",[
        (-.52,.40,1.186),(-.29,.49,1.19),(.17,.28,1.195),
        (.57,.19,1.193),(.87,-.08,1.19),(1.30,-.54,1.163),
        (1.53,-.85,1.135),(1.55,-1.00,.98),(1.57,-1.00,.78)
    ],.043,mats["syrup"])
    syrup_curve("second amber ribbon",[
        (-.60,-.48,1.177),(-.33,-.60,1.182),(.07,-.66,1.19),
        (.50,-.73,1.186),(.85,-.83,1.177),(.99,-1.12,1.15),
        (1.02,-1.23,.99)
    ],.029,mats["syrup"])
    bpy.ops.mesh.primitive_cube_add(size=1,location=(-.24,-.19,1.245))
    butter=assign(bpy.context.object,"soft cuboid butter",mats["butter"])
    butter.dimensions=(.30,.27,.12)
    butter.rotation_euler.z=.22
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    bevel=butter.modifiers.new("butter soft corners","BEVEL")
    bevel.width=.035
    bevel.segments=5
    butter.modifiers.new("weighted normals","WEIGHTED_NORMAL")
