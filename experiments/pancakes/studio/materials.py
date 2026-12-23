"""V4 edible procedural shading with broad toast gradient and porous crumb."""
import bpy
def base(name,color,roughness=.7):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*color,1)
    p.inputs["Roughness"].default_value=roughness
    return m,p,m.node_tree.nodes,m.node_tree.links

def noise(nodes,scale,detail=3):
    n=nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value=scale
    n.inputs["Detail"].default_value=detail
    n.inputs["Roughness"].default_value=.65
    return n

def setup():
    edge,p,n,l=base("sponge crust | pores and toast",(.34,.14,.045),.89)
    tex=nodes_texture=n.new("ShaderNodeTexCoord")
    coarse=noise(n,11.5,4)
    l.new(tex.outputs["Generated"],coarse.inputs["Vector"])
    ramp=n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position=.33
    ramp.color_ramp.elements[0].color=(.14,.055,.018,1)
    ramp.color_ramp.elements[1].position=.68
    ramp.color_ramp.elements[1].color=(.67,.35,.13,1)
    l.new(coarse.outputs["Fac"],ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"],p.inputs["Base Color"])
    pores=noise(n,105,3)
    l.new(tex.outputs["Generated"],pores.inputs["Vector"])
    bump=n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value=.39
    bump.inputs["Distance"].default_value=.036
    l.new(pores.outputs["Fac"],bump.inputs["Height"])
    l.new(bump.outputs["Normal"],p.inputs["Normal"])

    top,p,n,l=base("pancake surface | golden marbling",(.48,.18,.045),.87)
    tex=n.new("ShaderNodeTexCoord")
    broad=noise(n,5.3,5)
    l.new(tex.outputs["Generated"],broad.inputs["Vector"])
    mixed=n.new("ShaderNodeValToRGB")
    mixed.color_ramp.elements[0].position=.33
    mixed.color_ramp.elements[0].color=(.17,.064,.017,1)
    mixed.color_ramp.elements[1].position=.69
    mixed.color_ramp.elements[1].color=(.72,.40,.155,1)
    mixed.color_ramp.elements.new(.50).color=(.50,.225,.065,1)
    l.new(broad.outputs["Fac"],mixed.inputs["Fac"])
    voro=n.new("ShaderNodeTexVoronoi")
    voro.inputs["Scale"].default_value=115
    l.new(tex.outputs["Generated"],voro.inputs["Vector"])
    speck=n.new("ShaderNodeValToRGB")
    speck.color_ramp.elements[0].position=.035
    speck.color_ramp.elements[0].color=(.24,.15,.10,1)
    speck.color_ramp.elements[1].position=.16
    speck.color_ramp.elements[1].color=(1,1,1,1)
    l.new(voro.outputs["Distance"],speck.inputs["Fac"])
    multiply=n.new("ShaderNodeMixRGB")
    multiply.blend_type="MULTIPLY"
    multiply.inputs[0].default_value=.42
    l.new(mixed.outputs["Color"],multiply.inputs[1])
    l.new(speck.outputs["Color"],multiply.inputs[2])
    l.new(multiply.outputs["Color"],p.inputs["Base Color"])
    pore=noise(n,135,3)
    l.new(tex.outputs["Generated"],pore.inputs["Vector"])
    bump=n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value=.37
    bump.inputs["Distance"].default_value=.027
    l.new(pore.outputs["Fac"],bump.inputs["Height"])
    l.new(bump.outputs["Normal"],p.inputs["Normal"])

    syrup,p,n,l=base("transparent amber honey | absorption",(.63,.24,.035),.11)
    p.inputs["Transmission Weight"].default_value=.92
    p.inputs["IOR"].default_value=1.475
    p.inputs["Coat Weight"].default_value=.655
    p.inputs["Coat Roughness"].default_value=.09
    volume=n.new("ShaderNodeVolumeAbsorption")
    volume.inputs["Color"].default_value=(.82,.38,.07,1)
    volume.inputs["Density"].default_value=.4
    output=n.get("Material Output")
    l.new(volume.outputs["Volume"],output.inputs["Volume"])
    plate,*_=base("ivory matte glazed stoneware",(.73,.65,.49),.25)
    wood,p,n,l=base("dark walnut wood",(.11,.055,.029),.67)
    tex=noise(n,7,3)
    wave=n.new("ShaderNodeTexWave")
    wave.wave_type="BANDS"
    wave.inputs["Scale"].default_value=4.2
    ramp=n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color=(.048,.022,.009,1)
    ramp.color_ramp.elements[1].color=(.23,.12,.06,1)
    l.new(wave.outputs["Color"],ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"],p.inputs["Base Color"])
    butter,*_=base("melted butter sheen",(.89,.67,.26),.3)
    return dict(edge=edge,top=top,syrup=syrup,plate=plate,wood=wood,butter=butter)
