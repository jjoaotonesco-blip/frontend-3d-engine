"""Isolated Mantaflow viscous liquid proof; Blender 4.5."""
import bpy, os, math
from mathutils import Vector
out=os.path.abspath(os.environ.get("HONEY_OUT","honey-output"))
os.makedirs(out,exist_ok=True)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
s=bpy.context.scene
s.frame_start=1
s.frame_end=72
s.render.fps=24
s.unit_settings.system='METRIC'
def cube(name,loc,scale):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=bpy.context.object
    o.name=name
    o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return o
def fluid(o,kind):
    m=o.modifiers.new(kind,'FLUID')
    m.fluid_type=kind
    bpy.context.view_layer.update()
    return m
domain=cube("Honey domain",(0,0,1.8),(5.5,5.5,4.0))
ds=fluid(domain,'DOMAIN').domain_settings
ds.domain_type='LIQUID'
ds.resolution_max=64
ds.cache_type='ALL'
ds.cache_directory=os.path.join(out,'cache')
ds.cache_frame_start=1
ds.cache_frame_end=72
ds.use_mesh=True
ds.use_diffusion=True
ds.viscosity_base=5
ds.viscosity_exponent=3
ds.surface_tension=0.07
for i in range(5):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=1.65-i*.025,depth=.22,location=(0,0,.18+i*.22))
    o=bpy.context.object
    o.name=f"Collision pancake {i}"
    fluid(o,'EFFECTOR')
floor=cube("Collision plate",(0,0,-.04),(5,5,.12))
fluid(floor,'EFFECTOR')
bpy.ops.mesh.primitive_uv_sphere_add(radius=.15,location=(.55,0,3.2))
source=bpy.context.object
fs=fluid(source,'FLOW').flow_settings
fs.flow_type='LIQUID'
fs.flow_behavior='INFLOW'
fs.use_inflow=True
fs.keyframe_insert(data_path='use_inflow',frame=1)
fs.keyframe_insert(data_path='use_inflow',frame=45)
fs.use_inflow=False
fs.keyframe_insert(data_path='use_inflow',frame=46)
source.hide_render=True
bpy.ops.object.select_all(action='DESELECT')
domain.select_set(True)
bpy.context.view_layer.objects.active=domain
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,'honey_sim.blend'))
bpy.ops.fluid.bake_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,'honey_sim.blend'))
import json
stats=[]
for frame in (1,24,48,72):
    s.frame_set(frame)
    dg=bpy.context.evaluated_depsgraph_get()
    obj=domain.evaluated_get(dg)
    mesh=obj.to_mesh()
    stats.append(dict(frame=frame,vertices=len(mesh.vertices),faces=len(mesh.polygons)))
    obj.to_mesh_clear()
with open(os.path.join(out,'stats.json'),'w') as f: json.dump(stats,f)
assert max(x['vertices'] for x in stats)>100,stats
print('HONEY_SIM_PROOF',stats)
