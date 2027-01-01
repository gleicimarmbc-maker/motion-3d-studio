"""Original reusable visual construction geometry. Dimensions are illustrative, not engineering specifications."""
import bpy, math, sys
from mathutils import Vector
from pathlib import Path
bpy.ops.wm.read_factory_settings(use_empty=True)
ROOT=Path(sys.argv[sys.argv.index('--')+1]).resolve()
def mat(name,color,rough=.7,metal=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    return m
def texmat(name,color,folder,rough=.7):
    m=mat(name,color,rough);dir=ROOT/'texturas'/folder;n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF')
    for glob,socket in [('*diff*','Base Color'),('*rough*','Roughness'),('*nor_gl*','Normal')]:
        arr=list(dir.glob(glob))
        if not arr:continue
        t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(arr[0]),check_existing=True);t.image.pack()
        if socket!='Base Color':t.image.colorspace_settings.name='Non-Color'
        if socket=='Normal':
            nn=n.new('ShaderNodeNormalMap');l.new(t.outputs['Color'],nn.inputs['Color']);l.new(nn.outputs['Normal'],p.inputs[socket])
        else:l.new(t.outputs['Color'],p.inputs[socket])
    return m
steel=mat('Aco zincado',(.54,.56,.59),.27,1)
rebar=mat('Aco com oxidacao leve',(.29,.18,.12),.55,.8)
orange=mat('Tela protetora laranja',(.91,.16,.025),.65)
clay=texmat('Ceramica de tijolo',(.52,.20,.10),'brick_floor_02')
wood=texmat('Madeira de caixote',(.43,.27,.14),'oak_wood_planks')
concrete=texmat('Concreto',(.47,.45,.42),'dirty_concrete')
col=None; offset=Vector((0,0,0))
def group(name,x):
    global col,offset
    col=bpy.data.collections.new(name);bpy.context.scene.collection.children.link(col);col.asset_mark();offset=Vector((x,0,0));col.instance_offset=offset
def attach(obj,name,m):
    obj.name=name
    for c in list(obj.users_collection):c.objects.unlink(obj)
    col.objects.link(obj);obj.data.materials.append(m);return obj
def box(name,loc,dim,m,bevel=.004):
    bpy.ops.mesh.primitive_cube_add(size=1,location=Vector(loc)+offset);o=bpy.context.object;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bevel:
        v=o.modifiers.new('Bordas naturais','BEVEL');v.width=bevel;v.segments=2
        o.modifiers.new('Normais','WEIGHTED_NORMAL')
    return attach(o,name,m)
def bar(name,a,b,r,m,verts=12):
    a,b=Vector(a)+offset,Vector(b)+offset;v=b-a
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=v.length,location=(a+b)*.5);o=bpy.context.object;o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    for p in o.data.polygons:p.use_smooth=True
    return attach(o,name,m)
def mesh(name,vertices,faces,m):
    data=bpy.data.meshes.new(name);data.from_pydata(vertices,[],faces);data.update();o=bpy.data.objects.new(name,data);o.location=offset;col.objects.link(o);data.materials.append(m);return o
group('Tela de seguranca laranja',0)
for i in range(21):bar('Fio vertical',(i*.10,0,0),(i*.10,0,1.2),.007,orange,8)
for i in range(13):bar('Fio horizontal',(0,0,i*.1),(2,0,i*.1),.007,orange,8)
for x in [0,1,2]:bar('Poste',(x,0,-.15),(x,0,1.3),.018,steel)
group('Telha ondulada metalica',3)
v=[];f=[]
for j in range(2):
 for i in range(121):
  x=i*.01;v.append((x,j*2.5,.022*math.sin(2*math.pi*x/.12)))
for i in range(120):f.append((i,i+1,122+i,121+i))
o=mesh('Chapa ondulada',v,f,steel);m=o.modifiers.new('Espessura','SOLIDIFY');m.thickness=.001
group('Grade metalica',6)
for i in range(11):bar('Montante',(i*.1,0,0),(i*.1,0,1),.012,steel)
for z in (0,.5,1):bar('Travessa',(0,0,z),(1,0,z),.015,steel)
group('Trelica ilustrativa',9)
for y,z in [(-.07,0),(.07,0),(0,.16)]:bar('Longarina',(0,y,z),(3,y,z),.009,rebar)
for i in range(15):
 x=i*.2
 for y in (-.07,.07):bar('Diagonal',(x,y,0),(x+.1,0,.16),.006,rebar);bar('Diagonal',(x+.1,0,.16),(x+.2,y,0),.006,rebar)
group('Armadura de coluna ilustrativa',13)
for x in (-.1,.1):
 for y in (-.1,.1):bar('Vergalhao',(x,y,0),(x,y,2.5),.009,rebar)
for i in range(13):
 z=.1+i*.18
 for a,b in [((-.1,-.1,z),(.1,-.1,z)),((.1,-.1,z),(.1,.1,z)),((.1,.1,z),(-.1,.1,z)),((-.1,.1,z),(-.1,-.1,z))]:bar('Estribo',a,b,.004,rebar,8)
group('Coluna de concreto ilustrativa',16)
box('Coluna',(.0,.0,1.25),(.25,.25,2.5),concrete,.007)
group('Caixote de madeira',18)
for i in range(5):
 box('Tabua fundo',(0,-.3+i*.15,.03),(.8,.14,.06),wood)
 for x in (-.4,.4):box('Tabua lado',(x,0,.11+i*.11),(.035,.74,.10),wood)
 for y in (-.37,.37):box('Tabua frente',(0,y,.11+i*.11),(.76,.035,.10),wood)
for x in (-.38,.38):
 for y in (-.35,.35):box('Sarrafão',(x,y,.32),(.06,.06,.64),wood)
group('Tijolo macico',20)
box('Tijolo',(.1,.05,.033),(.2,.1,.066),clay,.002)
group('Bloco ceramico de 8 furos ilustrativo',21)
# Open longitudinal holes formed by thin clay webs, with real openings through length.
length=.19; width=.14;height=.19;wall=.009
for x in (0,width-wall):box('Casca lateral',(x+wall/2,length/2,height/2),(wall,length,height),clay,.001)
for z in (0,height-wall,height/2-wall/2):box('Travessa ceramica',(width/2,length/2,z+wall/2),(width,length,wall),clay,.001)
for i in (1,2,3):box('Alma ceramica',(width*i/4,length/2,height/2),(wall,length,height),clay,.001)
group('Forma de pilar - paineis desmontaveis (visual)',24)
# Geometria de cena, não especificação de dimensionamento ou escoramento.
for side in (-1,1):
 box('Painel lateral removivel',(side*.15,0,1.2),(.035,.32,2.4),wood,.002)
 box('Painel frontal removivel',(0,side*.17,1.2),(.33,.035,2.4),wood,.002)
 for z in (.35,1.1,1.85):
  box('Travessa visual lateral',(side*.19,0,z),(.045,.41,.065),wood,.002)
  box('Travessa visual frontal',(0,side*.21,z),(.42,.045,.065),wood,.002)
 for y in (-.12,.12):
  bar('Escora de cena',(side*.18,y,1.35),(side*.8,y,0),.025,steel)
group('Forma de viga - calha desmontavel (visual)',27)
box('Painel inferior',(1,0,.10),(2,.32,.035),wood,.002)
for side in (-1,1):
 box('Painel lateral removivel',(1,side*.17,.29),(2,.035,.40),wood,.002)
 for x in (.2,.8,1.4,1.8):
  box('Travessa visual',(x,side*.20,.30),(.065,.045,.43),wood,.002)
for x in (.25,1,1.75):
 bar('Escora vertical de cena',(x,0,-1.3),(x,0,.08),.025,steel)
group('Forma de fundacao - caixa aberta (visual)',30)
for side in (-1,1):
 box('Painel longitudinal',(0,side*.39,.20),(1.25,.035,.40),wood,.002)
 box('Painel transversal',(side*.63,0,.20),(.035,.8,.40),wood,.002)
 for x in (-.45,0,.45):
  box('Estaca visual',(x,side*.43,.19),(.055,.055,.50),wood,.002)
group('Forma de baldrame - canal de madeira (visual)',33)
for side in (-1,1):
 box('Painel longitudinal removivel',(1,side*.16,.16),(2,.035,.32),wood,.002)
 for x in (.12,.68,1.25,1.88):
  box('Estaca visual',(x,side*.20,.16),(.055,.055,.44),wood,.002)
for x in (0,2):box('Painel de topo',(x,0,.16),(.035,.36,.32),wood,.002)
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'presets'/'construction_components.blend'))
