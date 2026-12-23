"""V4 seamless studio, macro composition and four evidence angles."""
import bpy
from mathutils import Vector

VIEWS={
    "hero":((4.8,-7.4,4.6),(0,0,.96),62),
    "front":((.1,-8.7,2.7),(0,0,.88),70),
    "side":((8.5,.15,3.0),(0,0,.88),70),
    "three_quarter":((5.4,-5.7,5.6),(0,0,.94),65),
}
def point_at(obj,target):
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat("-Z","Y").to_euler()

def lighting():
    world=bpy.data.worlds.new("soft warm studio ambient")
    bpy.context.scene.world=world
    world.use_nodes=True
    world.node_tree.nodes["Background"].inputs["Color"].default_value=(.19,.15,.13,1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value=.32
    for name,position,power,color,size in [
        ("giant key",(-4,-5,8),1100,(1,.87,.72),7),
        ("amber strip rim",(4,3,6),760,(1,.77,.53),5),
        ("cool broad fill",(2,-5,5),390,(.78,.87,1),6)]:
        bpy.ops.object.light_add(type="AREA",location=position)
        ob=bpy.context.object
        ob.name=name
        ob.data.energy=power
        ob.data.shape="DISK"
        ob.data.size=size
        ob.data.color=color
        point_at(ob,(0,0,1.0))
    bpy.ops.object.camera_add()
    cam=bpy.context.object
    bpy.context.scene.camera=cam
    cam.data.type="PERSP"
    cam.data.dof.use_dof=True
    cam.data.dof.aperture_fstop=6.3
    cam.data.dof.focus_distance=9.0
    set_view(cam,"hero")
    return cam

def set_view(cam,name):
    pos,target,focal=VIEWS[name]
    cam.location=pos
    point_at(cam,target)
    cam.data.lens=focal
    cam.data.dof.focus_distance=(Vector(target)-cam.location).length
