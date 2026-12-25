#!/usr/bin/env python3
"""Independently reopen the received native specimen and its actual image."""
import hashlib
import json
import pathlib
import sys
import bpy
from bpy_extras.object_utils import world_to_camera_view

base = pathlib.Path(sys.argv[sys.argv.index('--') + 1])
receipt = json.loads((base / 'receipt.json').read_text())
audit = json.loads((base / 'import-audit.json').read_text())
scene = bpy.context.scene
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
require = lambda ok, message: None if ok else (_ for _ in ()).throw(AssertionError(message))
require(sha(pathlib.Path(bpy.data.filepath)) == receipt['sceneSha256'], 'native scene checksum')
require(scene.render.engine == 'CYCLES' and scene.cycles.device == 'CPU', 'actual saved Cycles CPU')
require(scene.cycles.use_denoising is False and scene.cycles.samples == 128, 'saved raw 128-sample settings')
require((scene.render.resolution_x, scene.render.resolution_y) == (1280, 960), 'saved image size')
mesh_names = {item['name'] for item in audit['geometry']}
objects = [obj for obj in scene.objects if obj.name in mesh_names]
require(len(objects) == 4, 'four source parts reopened')
points = []
triangles = 0
for obj in objects:
    obj.data.calc_loop_triangles()
    triangles += len(obj.data.loop_triangles)
    require(len(obj.data.uv_layers) == 2, 'both source UV sets reopened')
    points.extend(obj.matrix_world @ vertex.co for vertex in obj.data.vertices)
require(triangles == 39936, 'all original triangles reopened')
packed_hashes = {hashlib.sha256(image.packed_file.data).hexdigest()
                 for image in bpy.data.images if image.packed_file}
require(packed_hashes == {item['sha256'] for item in audit['sourceTextures']}, 'original texture bytes reopened')
require(all(bpy.data.materials.get(item['name']) for item in audit['materials']), 'all six materials reopened')
variant_ui_enabled_for_readback = not hasattr(scene, 'gltf2_KHR_materials_variants_variants')
if variant_ui_enabled_for_readback:
    # The saved ID data is retained, but a fresh Blender process must register
    # the native glTF variant UI property types before it can read that data.
    bpy.context.preferences.addons['io_scene_gltf2'].preferences.KHR_materials_variants_ui = True
variants = [item.name for item in scene.gltf2_KHR_materials_variants_variants]
require(variants == ['Mango Velvet', 'Peacock Velvet'], 'both variants reopened')
bpy.context.view_layer.update()
projected = [world_to_camera_view(scene, scene.camera, point) for point in points]
require(all(.08 <= point.x <= .92 and .08 <= point.y <= .92 and point.z > 0 for point in projected), 'original chair fits camera')
image_path = base / receipt['images'][0]['name']
require(sha(image_path) == receipt['images'][0]['sha256'], 'native image checksum')
image = bpy.data.images.load(str(image_path), check_existing=False)
require(tuple(image.size) == (1280, 960), 'actual image dimensions')
result = {'schema': '3dthat.professional-asset.independent-readback/v1',
          'status': 'PASS', 'blender': bpy.app.version_string, 'engine': scene.render.engine,
          'device': scene.cycles.device, 'nativeSceneSha256': sha(pathlib.Path(bpy.data.filepath)),
          'imageSha256': sha(image_path), 'imageDimensions': list(image.size),
          'sourceMeshCount': len(objects), 'sourceTriangleCount': triangles,
          'originalTextureByteHashesPreserved': True, 'materialCountReceived': len(audit['materials']),
          'variantsReceived': variants, 'variantUiEnabledForReadback': variant_ui_enabled_for_readback,
          'completeChairInsideCamera': True,
          'scope': 'Native saved scene and produced image independently reopened. Not numerical BRDF equivalence, physical qualification or intended-device acceptance.'}
(base / 'independent-readback.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result))
