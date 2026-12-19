import bpy, math, os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
os.makedirs("output", exist_ok=True)
def material(name,color,metal=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF"); p.inputs["Base Color"].default_value=(*color,1); p.inputs["Metallic"].default_value=metal; p.inputs["Roughness"].default_value=.28
    return m
bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.32,major_segments=96,minor_segments=32)
o=bpy.context.object; o.data.materials.append(material("Brushed metal",(.25,.42,.55),.8))
for p in o.data.polygons:p.use_smooth=True
bpy.ops.export_scene.gltf(filepath=os.path.abspath("output/benchmark.glb"),export_format="GLB")
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.35))
bpy.context.object.data.materials.append(material("Floor",(.65,.65,.65)))
s=bpy.context.scene
s.render.engine="CYCLES"; s.cycles.device="CPU"; s.cycles.samples=24; s.cycles.use_denoising=True
s.render.resolution_x=800; s.render.resolution_y=600; s.render.resolution_percentage=100
s.world=bpy.data.worlds.new("Studio"); s.world.use_nodes=True
for pos,power,size in [((3,-4,6),900,5),((-4,-1,4),650,4),((1,5,5),1100,3)]:
    bpy.ops.object.light_add(type="AREA",location=pos); l=bpy.context.object; l.data.energy=power; l.data.shape="DISK"; l.data.size=size; l.rotation_euler=(-l.location).to_track_quat("-Z","Y").to_euler()
bpy.ops.object.camera_add(); c=bpy.context.object; s.camera=c; c.data.lens=48
for i,pos in enumerate([(4,-5,4),(-4,-5,3),(-4,5,4),(4,5,3)]):
    c.location=pos; c.rotation_euler=(-c.location).to_track_quat("-Z","Y").to_euler(); s.render.filepath=os.path.abspath(f"output/view-{i+1}.png"); bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath("output/benchmark.blend"))
