"""Create a portable Blender material library for ArchViz. Run with Blender -b -P."""
import bpy, sys
from pathlib import Path
bpy.ops.wm.read_factory_settings(use_empty=True)
def material(name,base,rough,metal=0,ior=1.45,transmission=0):
    m=bpy.data.materials.new(name);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF')
    for k,v in {'Base Color':base,'Roughness':rough,'Metallic':metal,'IOR':ior,'Transmission Weight':transmission}.items():p.inputs[k].default_value=v
    m.asset_mark();return m,p
water,p=material('Camazinga | Agua de piscina',(0.88,0.98,1,1),0.055,ior=1.333,transmission=1)
n=water.node_tree.nodes;l=water.node_tree.links
coord=n.new('ShaderNodeTexCoord');noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=22;noise.inputs['Detail'].default_value=3
b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.13;b.inputs['Distance'].default_value=.025
l.new(coord.outputs['Object'],noise.inputs['Vector']);l.new(noise.outputs['Fac'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal'])
# Use on a closed water mesh if using absorption; depth, lighting and tiles give the color.
absorb=n.new('ShaderNodeVolumeAbsorption');absorb.inputs['Color'].default_value=(.23,.67,.8,1);absorb.inputs['Density'].default_value=.18
l.new(absorb.outputs['Volume'],n.get('Material Output').inputs['Volume'])
material('Camazinga | Vidro transparente',(.99,.99,.99,1),.035,ior=1.5,transmission=1)
material('Camazinga | Espelho',(.92,.94,.95,1),.015,metal=1)
material('Camazinga | Aco escovado',(.64,.65,.67,1),.29,metal=1)
material('Camazinga | Porcelanato polido',(.83,.82,.78,1),.13)
material('Camazinga | Piso acetinado',(.65,.63,.57,1),.38)
for m in bpy.data.materials:
    if m.asset_data: m.asset_data.description='Camazinga 3D: ajuste a escala e valide com iluminação física.'
out=Path(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else Path('assets/presets/materials.blend')
out.parent.mkdir(parents=True,exist_ok=True);bpy.ops.wm.save_as_mainfile(filepath=str(out.resolve()))
