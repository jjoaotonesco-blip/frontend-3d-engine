"""Render V4 preview-first and optional full still via Blender bpy 4.5."""
import bpy,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import geometry,materials,cinematography
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,"still-output")
PREVIEW_ONLY=os.environ.get("PANCAKE_PREVIEW_ONLY","0")=="1"
os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.render.engine="CYCLES"
scene.cycles.device="CPU"
scene.cycles.samples=24
scene.cycles.use_denoising=True
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.render.film_transparent=False
scene.render.image_settings.color_mode="RGBA"
scene.view_settings.view_transform="AgX"
m=materials.setup()
geometry.setup_food(m)
geometry.add_syrup(m)
camera=cinematography.lighting()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"pancake_studio.blend"))
for view in (() if PREVIEW_ONLY else ("front","side","three_quarter")):
    cinematography.set_view(camera,view)
    scene.cycles.samples=16
    scene.render.resolution_x=720
    scene.render.resolution_y=480
    scene.render.filepath=os.path.join(OUT,view+".png")
    bpy.ops.render.render(write_still=True)
cinematography.set_view(camera,"hero")
scene.cycles.samples=16
scene.render.resolution_x=960
scene.render.resolution_y=540
scene.render.filepath=os.path.join(OUT,"hero_preview.png")
bpy.ops.render.render(write_still=True)
if not PREVIEW_ONLY:
    scene.cycles.samples=64
    scene.render.resolution_x=1920
    scene.render.resolution_y=1080
    scene.render.filepath=os.path.join(OUT,"hero_1920x1080.png")
    bpy.ops.render.render(write_still=True)
print("STILL_RENDER_COMPLETE", sorted(os.listdir(OUT)))
