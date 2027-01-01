"""Smoke-test imported models. Run Blender -b -P script -- asset paths…"""
import bpy, sys
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:]
for arg in args:
    p=Path(arg).resolve()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(p))
    meshes=sum(o.type=='MESH' for o in bpy.data.objects)
    rigs=sum(o.type=='ARMATURE' for o in bpy.data.objects)
    assert meshes>0,p
    assert all(i.packed_file or i.has_data or Path(bpy.path.abspath(i.filepath)).is_file() for i in bpy.data.images if i.source=='FILE'),p
    print('IMPORT_OK',p.name,'meshes',meshes,'rigs',rigs,'actions',len(bpy.data.actions),flush=True)
