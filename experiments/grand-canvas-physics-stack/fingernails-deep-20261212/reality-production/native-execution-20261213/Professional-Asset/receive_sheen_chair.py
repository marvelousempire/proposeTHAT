#!/usr/bin/env python3
"""Receive the pinned original Khronos/Wayfair specimen through native Blender.

Source geometry and materials are not replaced. The staging camera, area lights
and floor exist only to inspect this separate specimen. No room is modified.
"""
import argparse
import hashlib
import json
import math
import pathlib
import struct
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Quaternion, Vector


def require(ok, message):
    if not ok:
        raise RuntimeError("HOLD: " + message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def bounds(points):
    return {
        "min": [min(p[i] for p in points) for i in range(3)],
        "max": [max(p[i] for p in points) for i in range(3)],
    }


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat('-Z', 'Y').to_euler()


parser = argparse.ArgumentParser()
parser.add_argument('--asset', type=pathlib.Path, required=True)
parser.add_argument('--out', type=pathlib.Path, required=True)
parser.add_argument('--render', action='store_true')
parser.add_argument('--width', type=int, default=1280)
parser.add_argument('--samples', type=int, default=128)
args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
require(bpy.app.version >= (4, 3, 0), 'Blender 4.3 or later required for this receiving check')
require(640 <= args.width <= 2048 and 16 <= args.samples <= 256, 'bounded specimen settings')
raw = args.asset.read_bytes()
require(sha(raw) == 'f0af2a2b102d28d540236306ae19f8fb36842df76bd38cf76f063f9bd2853399', 'exact original asset pin')
require(raw[:4] == b'glTF' and struct.unpack_from('<I', raw, 4)[0] == 2, 'glTF 2 binary')
document_length = struct.unpack_from('<I', raw, 12)[0]
gltf = json.loads(raw[20:20 + document_length])
binary_start = 20 + document_length + 8
binary = raw[binary_start:]
args.out.mkdir(parents=True, exist_ok=False)

# Independently read original position accessors and author transforms. This
# checks scale and geometry; it does not manufacture or render a replacement.
source_meshes = {}
axis_conversion = Matrix.Rotation(math.pi / 2, 4, 'X')
for node in gltf['nodes']:
    if 'mesh' not in node:
        continue
    mesh = gltf['meshes'][node['mesh']]
    require(len(mesh['primitives']) == 1, 'expected original one-primitive parts')
    primitive = mesh['primitives'][0]
    accessor = gltf['accessors'][primitive['attributes']['POSITION']]
    view = gltf['bufferViews'][accessor['bufferView']]
    require(accessor['componentType'] == 5126 and accessor['type'] == 'VEC3', 'float positions')
    offset = view.get('byteOffset', 0) + accessor.get('byteOffset', 0)
    stride = view.get('byteStride', 12)
    q = node.get('rotation', [0, 0, 0, 1])
    transform = (Matrix.Translation(Vector(node.get('translation', [0, 0, 0]))) @
                 Quaternion((q[3], q[0], q[1], q[2])).to_matrix().to_4x4() @
                 Matrix.Diagonal((*node.get('scale', [1, 1, 1]), 1)))
    points = [axis_conversion @ transform @ Vector(struct.unpack_from('<3f', binary, offset + i * stride))
              for i in range(accessor['count'])]
    source_meshes[node['name']] = {
        'boundsMetresInBlenderAxes': bounds(points),
        'sourceVertices': accessor['count'],
        'sourceTriangles': gltf['accessors'][primitive['indices']]['count'] // 3,
    }
source_images = []
for image in gltf['images']:
    view = gltf['bufferViews'][image['bufferView']]
    blob = binary[view.get('byteOffset', 0):view.get('byteOffset', 0) + view['byteLength']]
    source_images.append({'bytes': len(blob), 'sha256': sha(blob)})

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.length_unit = 'METERS'
bpy.ops.import_scene.gltf(filepath=str(args.asset.resolve()))
bpy.context.view_layer.update()
imported_meshes = [obj for obj in scene.objects if obj.type == 'MESH']
require(len(imported_meshes) == len(source_meshes) == 4, 'four original parts')
geometry = []
all_points = []
for obj in imported_meshes:
    require(obj.name in source_meshes, 'source part identity retained')
    source = source_meshes[obj.name]
    points = [obj.matrix_world @ vert.co for vert in obj.data.vertices]
    all_points.extend(points)
    native_bounds = bounds(points)
    error = max(abs(native_bounds[side][i] - source['boundsMetresInBlenderAxes'][side][i])
                for side in ('min', 'max') for i in range(3))
    obj.data.calc_loop_triangles()
    require(len(obj.data.loop_triangles) == source['sourceTriangles'], 'source triangles retained')
    require(error < 0.00001, 'author scale/transform changed by more than ten micrometres')
    require(len(obj.data.uv_layers) == 2, 'both authored UV sets retained')
    geometry.append({'name': obj.name, 'sourceVertices': source['sourceVertices'],
                     'nativeVertices': len(obj.data.vertices), 'triangles': len(obj.data.loop_triangles),
                     'sourceBoundsMetres': source['boundsMetresInBlenderAxes'],
                     'nativeBoundsMetres': native_bounds, 'maxBoundsErrorMetres': error,
                     'uvLayers': [uv.name for uv in obj.data.uv_layers]})

native_images = [{'name': image.name, 'bytes': len(image.packed_file.data),
                  'sha256': sha(image.packed_file.data), 'size': list(image.size)}
                 for image in bpy.data.images if image.packed_file is not None]
require({item['sha256'] for item in source_images} == {item['sha256'] for item in native_images},
        'all seven embedded texture bytes retained')
materials = []
for source_material in gltf['materials']:
    material = bpy.data.materials.get(source_material['name'])
    require(material is not None, 'all original and variant materials received')
    nodes = list(material.node_tree.nodes)
    principled = next((n for n in nodes if n.type == 'BSDF_PRINCIPLED'), None)
    require(principled is not None, 'native material shading present')
    pbr = source_material.get('pbrMetallicRoughness', {})
    sheen = source_material.get('extensions', {}).get('KHR_materials_sheen')
    if sheen:
        require(abs(principled.inputs['Sheen Weight'].default_value - 1) < 0.00001, 'sheen enabled')
        require(abs(principled.inputs['Sheen Roughness'].default_value - sheen['sheenRoughnessFactor']) < 0.00001,
                'source sheen roughness retained')
        require(max(abs(a-b) for a,b in zip(principled.inputs['Sheen Tint'].default_value[:3], sheen['sheenColorFactor'])) < 0.00001,
                'source sheen tint retained')
    if 'metallicRoughnessTexture' not in pbr:
        require(abs(principled.inputs['Metallic'].default_value - pbr.get('metallicFactor', 1)) < 0.00001,
                'metallic factor retained, including flagged Peacock workaround')
    normal_nodes = [n for n in nodes if n.type == 'NORMAL_MAP']
    if 'normalTexture' in source_material:
        require(len(normal_nodes) == 1 and abs(normal_nodes[0].inputs['Strength'].default_value - .6) < 0.00001,
                'authored normal-map strength retained')
    mappings = [{'name': n.name, 'location': list(n.inputs['Location'].default_value),
                 'rotation': list(n.inputs['Rotation'].default_value), 'scale': list(n.inputs['Scale'].default_value)}
                for n in nodes if n.type == 'MAPPING']
    materials.append({'name': material.name,
                      'metallic': principled.inputs['Metallic'].default_value,
                      'metallicLinked': principled.inputs['Metallic'].is_linked,
                      'roughness': principled.inputs['Roughness'].default_value,
                      'roughnessLinked': principled.inputs['Roughness'].is_linked,
                      'sheenWeight': principled.inputs['Sheen Weight'].default_value,
                      'sheenTint': list(principled.inputs['Sheen Tint'].default_value),
                      'sheenRoughness': principled.inputs['Sheen Roughness'].default_value,
                      'normalStrengths': [n.inputs['Strength'].default_value for n in normal_nodes],
                      'textureTransforms': mappings,
                      'textureNodeCount': len([n for n in nodes if n.type == 'TEX_IMAGE'])})

variants = [variant.name for variant in scene.gltf2_KHR_materials_variants_variants]
require(variants == ['Mango Velvet', 'Peacock Velvet'], 'both original variants received')
full_bounds = bounds(all_points)
dimensions = [full_bounds['max'][i] - full_bounds['min'][i] for i in range(3)]
audit = {'schema': '3dthat.professional-asset.native-receiving/v1',
         'sourceAssetSha256': sha(raw), 'receiverSha256': sha(pathlib.Path(__file__).read_bytes()),
         'sourceRepository': 'KhronosGroup/glTF-Sample-Assets',
         'sourceGitBlobSha': '6652347f769f090f76688b727134aef92a9213b9',
         'sourceCreator': 'Eric Chadwick / Wayfair, LLC, 2020',
         'blender': bpy.app.version_string, 'geometry': geometry,
         'dimensionsMetresInBlenderAxes': dimensions,
         'sourceTextures': source_images, 'nativePackedTextures': native_images,
         'materials': materials, 'variants': variants, 'renderedVariant': 'Mango Velvet (source default)',
         'importCaveats': [
             'Blender maps glTF sheen into its own Principled BRDF; numerical visual equivalence is not established.',
             'Baked occlusion texture is retained in the glTF settings node for re-export, but does not affect Blender shading. Cycles computes geometric light transport.',
             'Peacock Velvet metallicFactor 1.0 is the source author\'s expressly nonphysical appearance workaround. It is retained and is not used in the default Mango render.',
             'Source dimensions are preserved in metres; correspondence to a manufactured real product is not claimed.',
         ],
         'assetAltered': False, 'roomFurnitureReplaced': False, 'physicsQualified': False,
         'visualAcceptance': False, 'independentSAHQualification': False}
(args.out / 'import-audit.json').write_text(json.dumps(audit, indent=2) + '\n')

# Native scene for inspecting this original asset. These are ordinary Blender
# lights and a camera; every chair mesh, texture and authored material is retained.
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = args.samples
scene.cycles.use_denoising = False  # Explicit: this installed build lacks OpenImageDenoise.
scene.cycles.max_bounces = 10
scene.render.resolution_x = args.width
scene.render.resolution_y = round(args.width * 3 / 4)
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.view_settings.view_transform = 'AgX'
scene.render.film_transparent = False
world = bpy.data.worlds.new('Specimen neutral world')
world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (.2, .2, .2, 1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value = .25
scene.world = world
center = Vector([(full_bounds['min'][i] + full_bounds['max'][i]) / 2 for i in range(3)])
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, full_bounds['min'][2] - .0001))
floor = bpy.context.object
floor.name = 'Receiving specimen stage (not part of original asset)'
mat = bpy.data.materials.new('Neutral receiving floor')
mat.use_nodes = True
mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.18, .18, .18, 1)
mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .65
floor.data.materials.append(mat)
for name, offset, energy, size in [
    ('Receiving key', (-1.8, -2.0, 2.2), 450, 2.0),
    ('Receiving fill', (2.0, -.5, 1.3), 180, 1.8),
    ('Receiving rim', (.5, 1.5, 2.0), 300, 1.6),
]:
    data = bpy.data.lights.new(name, 'AREA')
    data.energy = energy
    data.shape = 'DISK'
    data.size = size
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = center + Vector(offset)
    aim(obj, center)
data = bpy.data.cameras.new('Specimen receiving camera')
camera = bpy.data.objects.new('Specimen receiving camera', data)
scene.collection.objects.link(camera)
scene.camera = camera
data.lens = 55
data.clip_start = .01
data.clip_end = 500
camera.location = center + Vector((1.2, -1.7, .65))
aim(camera, center)
for _ in range(200):
    bpy.context.view_layer.update()
    projected = [world_to_camera_view(scene, camera, p) for p in all_points]
    if all(.08 <= p.x <= .92 and .08 <= p.y <= .92 and p.z > 0 for p in projected):
        break
    camera.location = center + (camera.location - center) * 1.025
else:
    raise RuntimeError('HOLD: specimen camera framing failed')
scene.render.filepath = str((args.out / 'SheenChair-Mango-Cycles.png').resolve())
blend = args.out / 'SheenChair-Native-Receiving.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(blend.resolve()))
receipt = {'schema': '3dthat.professional-asset.native-production/v1',
           'sourceAssetSha256': sha(raw), 'receiverSha256': sha(pathlib.Path(__file__).read_bytes()),
           'sceneSha256': sha(blend.read_bytes()), 'blender': bpy.app.version_string,
           'device': 'CPU', 'denoisingEnabled': False,
           'renderSettings': {'width': scene.render.resolution_x, 'height': scene.render.resolution_y,
                              'samples': scene.cycles.samples, 'threads': scene.render.threads},
           'meshCount': 4, 'triangles': sum(item['triangles'] for item in geometry),
           'images': [], 'scope': 'Separate native receiving specimen of original professionally authored asset; no room replacement or physical accuracy acceptance',
           'visualAcceptance': False, 'physicsQualified': False}
if args.render:
    bpy.ops.render.render(write_still=True)
    image_path = pathlib.Path(scene.render.filepath)
    require(image_path.stat().st_size > 1000, 'native render was not produced')
    receipt['images'] = [{'name': image_path.name, 'bytes': image_path.stat().st_size,
                          'sha256': sha(image_path.read_bytes())}]
(args.out / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt))
