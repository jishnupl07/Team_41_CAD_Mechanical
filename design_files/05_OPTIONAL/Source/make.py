import os,sys,math,json,csv,ezdxf
from pathlib import Path
import cadquery as cq
from itertools import combinations
os.chdir(Path(__file__).resolve().parents[1])
for d in ('LASER','PRINT','../mesh'):Path(d).mkdir(exist_ok=True)
A=cq.Assembly(name='Team41_Trial41');parts=[];flat=[];meta=[];inv=[]
pal=dict(clear='a9d7df',base='72a3be',rotor='15998f',horn='e4ecf2',wall='478398',gate='ed7a36',bo='ffc22c',servo='2e58a5',pcb='10615a',lens='272d3c',hub='2b4355',bin='f3af3b',top='67b9be',tube='86a8be')
def B(w,l,h):return cq.Workplane('XY').box(w,l,h,centered=(True,True,False))
def D(r,h):return cq.Workplane('XY').circle(r).extrude(h)
def tr(sh,p,rx=0,rz=0):
 if rx:sh=sh.rotate((0,0,0),(1,0,0),rx)
 if rz:sh=sh.rotate((0,0,0),(0,0,1),rz)
 return sh.translate(p)
def add(n,s,col,typ='ref'):
 v=s.val();assert v.isValid() and len(v.Solids())==1,n
 b=v.BoundingBox();parts.append((n,v,b));h=pal[col];A.add(v,name=n,color=cq.Color(*[int(h[i:i+2],16)/255 for i in (0,2,4)]))
 v.exportStl('../mesh/'+n+'.stl',.04,.09);meta.append((n,col,h));inv.append([n,typ,*[round(x,3) for x in (v.Center().x,v.Center().y,v.Center().z,b.xlen,b.ylen,b.zlen)]])
def plate(n,w,l,p,col='clear',holes=(),rx=0,rz=0,poly=None):
 if poly:s=cq.Workplane('XY').polyline(poly).close().extrude(3)
 elif l==0:s=D(w/2,3)
 else:s=B(w,l,3)
 for x,y,*ds in holes:
  if isinstance(ds[0],list):
   s=s.cut(cq.Workplane("XY").polyline(ds[0]).close().extrude(6).translate((x,y,-1)))
   continue
  s=s.cut((D(ds[0]/2,6) if len(ds)==1 else B(*ds,6)).translate((x,y,-1)))
 flat.append((n,w,l,holes,poly))
 add(n,tr(s,p,rx,rz),col,'laser')
def out(n,s):
 v=s.val();assert v.isValid() and len(v.Solids())==1
 b=v.BoundingBox();v.translate((-b.xmin,-b.ymin,-b.zmin)).exportStl('PRINT/'+n+'.stl',.015,.07)
def xy(x,y,z,a):
 t=math.radians(a);return x*math.cos(t)-y*math.sin(t),x*math.sin(t)+y*math.cos(t),z
plate('A01_base',250,286,(0,3,0),'base')
for i,x in enumerate((-78,75)):
 plate('A0'+str(2+i)+'_side',126,275,(x,83,140.5),'clear',[(0,-8,90,162),(0,104,90,50)],90,90)
# vertical panel, local y maps to height
slots=[(x,y,3.6,9) for x in [-64,64] for y in [-44,44]]
for x in [-46,0,46]:
 slots += [(x+i,j,4,10) for i in (-15,15) for j in (7,32)]
 add('E_buck'+str(x+46),B(25,19,46).translate((x,162.1,219)),'pcb')
slots += [(x,y,4,9) for x in (-47,-13) for y in (-33,-19)]
slots += [(37,-26,12.5),(7,-26,13,17)]
plate('A04_electronics',150,110,(0,146,223),'wall',slots,90)
add('E_driver',B(25,14,22).translate((-30,159.6,186)),'servo')
add('E_jack',tr(D(6,20),(37,152,197),90),'hub')
for x in (-64,64):
 for z in (179,267):add('E_post%d_%d'%(x+64,z),tr(D(3,5).cut(D(1.6,6)),(x,151,z),90),'horn')


# Bare mechanical PCB reference. Use instead of direct ties.
pcb=B(140,100,1.6)
for x in [-64,64]:
 for z in [-44,44]:pcb=pcb.cut(D(1.7,4).translate((x,z,-1)))
pcb=pcb.cut(D(11,4).translate((37,-26,-1))).cut(B(16,20,4).translate((7,-26,-1)))
add('E_PCB_reference',tr(pcb,(0,152.6,223),90),'wall')
def servo(n,x,z):
 b=B(12.4,22.8,23).translate((x,5.4,z-18.5))
 f=B(12.4,32.5,2.3).translate((x,5.4,z))
 for y in (-8.6,19.4):f=f.cut(D(1.1,4).translate((x,y,z-1)))
 add(n+'_MG90S',b.union(f).union(D(6,2.8).translate((x,0,z+4.5))).union(D(2.45,2.7).translate((x,0,z+7.3))),'servo')
 add(n+'_horn',B(20,6,2).translate((x,0,z+10)),'horn')
def mount(n,x,z,wfront,back,other=[]):
 y=(back-wfront)/2
 poly=[(-75,16),(-32,12),(-13,-9),(-9,-17),(9,-17),(13,-9),(32,12),(75,16),(75,64),(-75,64)] if n.startswith('B') else None
 if poly:poly=[(a,b-y) for a,b in poly]
 key=[(-6.85,-12.1),(-1.3,-12.1),(-1.3,-15.8),(1.3,-15.8),(1.3,-12.1),(6.85,-12.1),(6.85,12.1),(1.3,12.1),(1.3,15.8),(-1.3,15.8),(-1.3,12.1),(-6.85,12.1)]
 holes=[(x,5.4-y,key)]+[(a,b-y,d) for a,b,d in other]
 plate(n,150,wfront+back,(0,y,z),'wall',holes,poly=poly)
mount('B01_yaw',0,106,17,64)
servo('B02',0,109)
m=math.sqrt(.5)
jobs=[[],[]]
def piece(n,sh,p,rx=0,rz=0,col='top',job=0):
 jobs[job].append((n,sh))
 add(n,tr(sh,p,rx,rz),col,'print')
def panel(points):return cq.Workplane('XY').polyline(points).close().extrude(2)
piece('B03_floor',B(32,156,2),(0,-58*m,144-58*m),45,job=1)
for j,x in enumerate([-16,14]):
 rail=B(156,11,2);jobs[1].append(('B03_rail'+str(j),rail))
 add('B03_rail'+str(j),tr(B(2,156,11).translate((x+1,-58,2)),(0,0,144),45),'top','print')
piece('B03_stop',B(28,11,2),(0,12.5*m,144+27.5*m),135,job=1)
piece('B07_pad',B(20,18,2),(0,0,121),col='gate',job=1)
for i,x in enumerate([-8,6]):
 piece('B07_rib'+str(i),panel([(-9,0),(9,0),(9,30),(-9,12)]),(x,0,123),90,90,'gate',1)
mount('C01_gate',-38,199,20,58,[(0,0,30)])
servo('C02',-38,202)
plate('C03_shutter',61,36,(-12,0,214),'gate',poly=[(-30.5,-6),(-6,-6),(-6,-18),(30.5,-18),(30.5,18),(-6,18),(-6,6),(-30.5,6)])
plate('C06_collar',150,75,(0,17.5,217.6),'clear',[(0,-17.5,30)])

# feed ramp. underside rises from (15,225) to (51,261)
piece('C08_slope',B(36,36/m,2),(0,33,243),45)
for j,x in enumerate([-20,18]):
 piece('C08_side'+str(j),panel([(15,0),(51,0),(51,51),(15,15)]),(x,0,220.6),90,90)
for i in range(2):
 piece('C08_ring'+str(i),D(17.8,2).cut(D(15,3)),(0,0,220.6+i*2))
plate('F01_deck',156,172,(0,60,278),'base',[(0,16,16),(0,-24,32,20),(0,-60,12)]+[(i*62,y+16,14,3.5) for i in (-1,1) for y in (-11,11)]+[(x,y-60,4,13) for x in (-27,27) for y in (-9,9)])
rim=[]
for j in range(0,360,3):
 a=math.radians(j); r=50-3.2*max(0,1-min(j,360-j)/13)
 rim.append((r*math.cos(a),r*math.sin(a)))
plate('R01_wheel',100,100,(0,76,281),'rotor',[(0,0,10),(0,40,12.3),(8,0,3.4),(-8,0,3.4)],poly=rim)
for i,x in enumerate((-60,60)):add('S0'+str(i)+'_switch',B(8,16,6).translate((x,76,281)),'hub')
# Horizontal BO. Output axis +Z, motor can to +X. Strap plate on far side.
plate('M01_strap',80,42,(20,90.5,257),'wall',[(x-20,y-257,11,4) for x in (9,37) for y in (246,274)],90)
case=B(49,23,20).translate((13.5,76,253)).union(B(5,5,20).translate((-13,76,253)))
for x,y,d in [(-12.8,76,2.5),(21,67.3,3),(21,84.7,3)]:
 case=case.cut(D(d/2,24).translate((x,y,251)))
add('M03_BO',case,'bo')
add('M04_motor',B(15,19,16).translate((45.5,76,255)),'hub')
def cutprofile(d,fl,h):return D(d/2,h).intersect(B(d+1,fl,h))
add('M05_axle',cutprofile(5.5,3.7,9).translate((0,76,273)),'horn')
# laminated shaft trial packs
for k,(d,f) in enumerate([(5.7,3.9),(5.95,4.3),(5.6,5.6)]):
 for j in range(5):
  sh=D(12 if j==4 else 4.8,2).cut(cutprofile(d,f,4))
  if j==4:
   for x in [-8,8]:sh=sh.cut(D(1.7,4).translate((x,0,-1)))
  n='M06_fit%d_%d'%(k,j)
  if k==0:piece(n,sh,(0,76,276+j*2),col='hub')
  else:jobs[0].append((n,sh))
# rear feet integral to left and right cheeks
for j,x in enumerate([-17,15]):
 bottom=3.5 if j==0 else 5.5
 piece('G_side'+str(j),panel([(102,bottom),(129,bottom),(129,0),(142,0),(142,26),(102,26)]),(x,0,281),90,90,'gate' if j else 'top')
for i,y in enumerate([104,126]):piece('G_end'+str(i),B(30,22.5,2),(0,y,295.75),90)
add('H02_board',B(40.5,27,1.6).translate((0,0,285)),'pcb')
for i in [-1,1]:add('H_pad'+str(i+1),B(6,22,4).translate((14*i,0,281)),'hub')
add('H03_lens',D(4.5,11).translate((0,0,274)),'lens')
# 5 open boxes on a 109 mm radius. 3 mm walls on top of the floor.
for j,a in enumerate([-60,-30,0,30,60]):
 def bp(n,w,l,x,y,z,rx=0,rz=0,col='clear'):
  plate('P%d_'%(j+1)+['Spare','M4','M5','M6','Check'][j]+'_'+n,w,l,xy(x,y-109,z,a),col,[],rx,a+rz)
 bp('floor',44,44,0,0,3,col='bin')
 for i,x in enumerate([-22,19]):bp('side'+str(i),44,29,x,0,20.5,90,90)
 for i,y in enumerate([-19,22]):bp('end'+str(i),38,29,0,y,20.5,90)
# Four square-cut trapezoids. Outside lower edges sit at Z310.
# All panel local +Z directions face inward. End panels extend past side edges.
from math import hypot,atan2,degrees
H=38; dx=30;dy=27.5
Lx=hypot(H,dx); Ly=hypot(H,dy)
Z=310+3*dx/Lx
def trap(n,b,t,length,angle,yaw,offset):
 pts=[(-b/2,0),(b/2,0),(t/2,length),(-t/2,length)]
 plate(n,t,length,offset,'top',rx=angle,rz=yaw,poly=pts)
# Match bottom inner heights. End panels' outer edge 0.1 above seat.
for j,yaw in enumerate([0,180]):
 x,y,z=xy(0,10+3*H/Ly,Z-3*dy/Ly,yaw)
 trap('G4_end'+str(j),38,98,Ly,degrees(atan2(H,dy)),yaw,(x,y+114,z))
for j,yaw in enumerate([-90,90]):
 x,y,z=xy(0,15+3*H/Lx,310,yaw)
 trim=3*dx/Lx*dy/H
 trap('G5_side'+str(j),20-2*trim,75-2*trim,Lx,degrees(atan2(H,dx)),yaw,(x,y+114,z))
plate('G6_seat',46,36,(0,114,307),'wall',[(0,0,30,20)])
for i,y in enumerate([-15,18]):plate('C9_end'+str(i),36,28,(0,y,185),'clear',rx=90)
for i,x in enumerate([-18,15]):plate('C9_side'+str(i),30,28,(x,0,185),'clear',rx=90,rz=90)
# Explicit flat print layout. Check all heights and spacing.
rows=[]
for k,job in enumerate(jobs):
 group=[];boxes=[]
 for n,sh in job:
  v=sh.val();b=v.BoundingBox()
  assert abs(b.zlen-2)<1e-6
  if k==0:
   if n.startswith('M06'):
    f,i=map(int,n[7:].split('_')); x=94+29*f;y=60 if i==4 else i*14
   else:
    x,y={'C08_slope':(0,0),'C08_side0':(42,0),'C08_side1':(0,57),'C08_ring0':(43,57),'C08_ring1':(43,98),'G_side0':(0,114),'G_side1':(90,90),'G_end0':(90,122),'G_end1':(125,122)}[n]
  else:
   x,y={'B03_floor':(0,0),'B03_rail0':(0,0),'B03_rail1':(0,0),'B03_stop':(75,0),'B07_pad':(75,18),'B07_rib0':(75,42),'B07_rib1':(100,42)}[n]
   if 'rail' in n:
    v=v.rotate((0,0,0),(0,0,1),90);b=v.BoundingBox();x=38+17*int(n[-1])
  assert all(x+b.xlen+2.99<=u or u+w+2.99<=x or y+b.ylen+2.99<=r or r+h+2.99<=y for u,r,w,h in boxes),n
  boxes.append((x,y,b.xlen,b.ylen))
  rows.append([k+1,n,x,y,round(b.xlen,2),round(b.ylen,2),2])
  group.append(v.translate((x-b.xmin,y-b.ymin,-b.zmin)))
 cq.Compound.makeCompound(group).exportStl('PRINT/'+['T41_Feed_2mm','T41_Chute_2mm'][k]+'.stl',.015,.07)
csv.writer(open('Print_key.csv','w',newline='')).writerows([['Job','Part','X','Y','W','H','Z']]+rows)
def ov(a,b):return all(min(getattr(a,k+'max'),getattr(b,k+'max'))-max(getattr(a,k+'min'),getattr(b,k+'min'))>.001 for k in 'xyz')
for (n,v,b),(q,r,f) in combinations(parts,2):
 if ov(b,f):
  vol=v.intersect(r).Volume()
  if vol>.001:print('OVERLAP',n,q,round(vol,2),flush=True)
for prefix,lo,hi,cen in [('B0',-60,60,0),('C03',-90,0,-38)]:
 for n,v,b in parts:
  if not (n.startswith(prefix) and (prefix=='C03' or n[2] in '37')):continue
  for angle in range(lo,hi+1,2 if prefix=="B0" else 5):
   part=v.rotate((cen,0,0),(cen,0,1),angle);bb=part.BoundingBox()
   for q,r,f in parts:
    if q.startswith('B0') and q[2] in '37' or q==n:continue
    if ov(bb,f) and part.intersect(r).Volume()>.001: print('MOTION',n,q,angle,flush=True)
json.dump(meta,open('../mesh/list.json','w'));json.dump(flat,open('../profiles.json','w'))
csv.writer(open('Part_positions_mm.csv','w',newline='')).writerows([['Name','Process','Centroid X','Y','Z','Span X','Y','Z']]+inv)
A.export('Trial41.step'); check=cq.importers.importStep('Trial41.step').solids().vals()
print('solids',len(check),len(parts),'valid',all(v.isValid() for v in check),'cuts',len(flat))
