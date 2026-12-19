import bpy as b, json,math,os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=False
s.render.resolution_percentage=100;s.render.film_transparent=False
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('studio');s.world.use_nodes=True
bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.8,.86,.95,1);bg.inputs[1].default_value=.76
mats={};items={}
def mat(name,hex):
 if name in mats:return mats[name]
 m=b.data.materials.new(name);m.use_nodes=True;nodes=m.node_tree.nodes
 c=nodes['Principled BSDF'];c.inputs['Base Color'].default_value=[(int(hex[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1]
 c.inputs['Roughness'].default_value=.32
 if name in ('sample','metal','shaft'):c.inputs['Metallic'].default_value=.7
 if name in ('clear','base'):
  c.inputs['Base Color'].default_value=(.29,.58,.73,1)
  c.inputs['Alpha'].default_value=.245 if name=='clear' else .62
  c.inputs['Roughness'].default_value=.18
  f=nodes.new('ShaderNodeFresnel');f.inputs[0].default_value=1.5
  a=nodes.new('ShaderNodeMath');a.operation='ADD';a.inputs[1].default_value=.17 if name=='clear' else .5
  m.node_tree.links.new(f.outputs[0],a.inputs[0]);m.node_tree.links.new(a.outputs[0],c.inputs['Alpha'])
 mats[name]=m;return m
for name,col,h in json.load(open('mesh/list.json')):
 b.ops.wm.stl_import(filepath=os.path.abspath('mesh/'+name+'.stl'))
 o=b.context.object;items[name]=o;o.name=name;o.data.materials.append(mat(col,h))
 md=o.modifiers.new('edge highlights','BEVEL');md.width=.24;md.segments=2
 md=o.modifiers.new('weighted','WEIGHTED_NORMAL')
b.ops.mesh.primitive_plane_add(size=3000,location=(0,0,-.3));b.context.object.data.materials.append(mat('ground','e9eef1'))
def light(p,power,size):
 b.ops.object.light_add(type='AREA',location=p);l=b.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=size;l.rotation_euler=(Vector((0,0,40))-l.location).to_track_quat('-Z','Y').to_euler()
light((-190,-250,380),1500000,260);light((250,-20,270),700000,200);light((-50,240,200),900000,180)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=3000
def shoot(name,loc,aim,scale,w,h):
 cam.location=loc;cam.rotation_euler=(Vector(aim)-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=scale;s.render.resolution_x=w;s.render.resolution_y=h;s.render.filepath=os.path.abspath(name+'.png');b.ops.render.render(write_still=True)
shoot('full',(245,-680,490),(0,0,147),515,1000,1100)
for n,o in items.items():o.hide_render=not n.startswith('P')
shoot('bins',(0,-390,540),(0,-90,14),294,1260,620)
for o in items.values():o.hide_render=False
shoot('rear',(-245,640,380),(0,96,211),365,900,840)
for n,o in items.items():o.hide_render=not n.startswith(('F','G','R','H','M','C'))
shoot('head',(220,-210,600),(0,64,279),250,1000,870)
for n,o in items.items():o.hide_render=not n.startswith(('F','M','H','R'))
for o in s.objects:
 if o.name.startswith('Plane'):o.hide_render=True
shoot('motor',(180,-260,-130),(15,62,270),195,850,720)

for n,o in items.items():o.hide_render=not n.startswith('G')
shoot('hopper',(90,-50,455),(0,114,321),141,820,660)
for n,o in items.items():o.hide_render=not n.startswith(('C9','C01','C03','B03'))
shoot('tube',(180,-320,280),(0,0,159),210,820,660)
