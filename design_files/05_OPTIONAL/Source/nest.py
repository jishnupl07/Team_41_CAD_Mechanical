import os,sys,csv,json,math,ezdxf
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
os.chdir(Path(__file__).resolve().parents[1])
flat=json.load(open('../profiles.json'))
def rect(w,h):return [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
items=[]
for j,(name,w,h,holes,poly) in enumerate(flat):
 pts=poly or rect(w,h)
 u,v=zip(*pts); x=min(u);y=min(v); w=max(u)-x;h=max(v)-y
 items.append((j+1,name,w,h,pts,holes,x,y))
W,H=400,300
def put(i,x,y,r=0):return x,y,r,items[i-1]
sets=[[put(1,4,4),put(2,257,4),put(5,279,58,1),put(7,289,228)],
 [put(3,4,4),put(9,133,4),put(4,133,180),put(10,293,4,1),put(6,295,110,1),put(8,29,58,1),put(11,27,224)]]
sets.append([])
for j in range(5):
 for k,x in enumerate([6,55,104,153,196]):
  sets[-1].append(put(12+5*j+k,x,6+54*j))
for i,(x,y) in enumerate([(242,5),(242,56),(242,108),(242,161),(242,214),(293,214),(242,255),(283,255),(318,255)]):
 sets[2].append(put(37+i,x,y))
c=Canvas('Trial41_Map.pdf',pagesize=(840,675));c.setTitle('Trial 4.1 acrylic cut identification')
reg=csv.writer(open('Cut_key.csv','w',newline=''));reg.writerow(['Map No','Part ID','Sheet','Lower left X','Lower left Y','Width','Height','Rotated 90 CCW'])
def label(x,y,s,h=10,b=False):
 c.setFont('Helvetica-Bold' if b else 'Helvetica',h);c.setFillColor(HexColor('#112d44'));c.drawString(x,y,s)
for sheet,ls in enumerate(sets,1):
 name='Trial41_'+str(sheet)+'_of_'+str(len(sets))+'_3mm'
 doc=ezdxf.new('R2010',units=4);ms=doc.modelspace()
 label(20,646,'TEAM 41    /    NUTPACK 4.1     +     ACRYLIC 3 mm',13,True);label(610,646,'SHEET %d / %d    |    400 x 300 mm'%(sheet,len(sets)),12,True)
 label(20,13,'ID numbers are for sorting only. Send the matching DXF at 1:1 in millimetres. Do not cut the sheet border. See Cut_key.csv.',10)
 c.setStrokeColor(HexColor('#b9cbd6'));c.rect(20,30,W*2,H*2)
 boxes=[]
 for X,Y,r,(j,n,w,h,pts,holes,x0,y0) in ls:
  a,b=(h,w) if r else (w,h)
  assert X>=4 and Y>=4 and X+a<=396 and Y+b<=296
  if j in (5,7,8,11):
   wall=257 if sheet==1 else 4
   assert wall+21<=X and X+a<=wall+105
   assert (55.5<=Y and Y+b<=211.5) or (223.5<=Y and Y+b<=267.5)
  else:assert all(X+a+2.99<=xx or xx+ww+2.99<=X or Y+b+2.99<=yy or yy+hh+2.99<=Y for xx,yy,ww,hh in boxes)
  boxes.append((X,Y,a,b));reg.writerow([j,n,sheet,round(X,2),round(Y,2),round(a,2),round(b,2),r])
  def convert(x,y):return (X+h-y+y0,Y+x-x0) if r else (X+x-x0,Y+y-y0)
  c.setStrokeColor(HexColor('#0d7082'));c.setLineWidth(.85)
  def polygon(points,fill):
   coords=[convert(x,y) for x,y in points];ms.add_lwpolyline(coords,close=True)
   path=c.beginPath()
   for i,(u,v) in enumerate(coords):(path.moveTo if i==0 else path.lineTo)(20+u*2,30+v*2)
   path.close();c.setFillColor(HexColor(fill));c.drawPath(path,stroke=1,fill=1)
  polygon(pts,'#d8efec')
  for x,y,*ds in holes:
   if isinstance(ds[0],list):polygon([(x+i,y+k) for i,k in ds[0]],'#ffffff')
   elif len(ds)==1:
    u,v=convert(x,y);ms.add_circle((u,v),ds[0]/2);c.setFillColor(HexColor('#ffffff'));c.circle(20+u*2,30+v*2,ds[0],fill=1)
   else:polygon([(x+i,y+k) for i,k in rect(*ds)],'#ffffff')
  label(20+X*2+(15 if j in (2,3) else a-5),30+Y*2+b-3,str(j).zfill(2),9,True)
 if sheet==3:
  for j,title in enumerate(['SPARE','M4','M5','M6','CHECK']):
   label(66,136+108*j,title+'     /     Floor, two long sides, two ends',8,True)
  label(716,224,'37-40   Hopper',10,True)
  label(712,471,'41   Support ring',10,True)
  label(728,544,'42-45   Tube',10,True)
 doc.saveas('LASER/'+name+'.dxf');c.showPage()
c.save()
assert sum(map(len,sets))==len(items)
