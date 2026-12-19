from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from pathlib import Path
import math
c=Canvas(str(Path(__file__).resolve().parents[1]/'Trial41_Placement.pdf'),pagesize=landscape(A4))
c.setTitle('Trial 4.1 | Box placement at actual size')
c.scale(mm,mm)
def label(x,y,s,size=3.7,weight='Helvetica'):
 c.setFillColor(HexColor('#133449'));c.setFont(weight,size);c.drawCentredString(x,y,s)
label(148.5,194,'TRIAL 4.1    /    FIVE OPEN BOXES    /    PAPER TEMPLATE',5.3,'Helvetica-Bold')
label(148.5,184,'Print A4 landscape at 100%. Check the 50 mm line. Place under the clear base, matching the front and side edges.')
c.translate(148.5,164)
c.setStrokeColor(HexColor('#24546b'));c.setLineWidth(.3)
c.line(-125,0,-125,-140);c.line(-125,-140,125,-140);c.line(125,-140,125,0)
c.setDash(2,1);c.line(-125,0,125,0);c.setDash()
label(0,4,'Chute pivot  /  125 from left, 140 from front')
c.circle(0,0,1)
for i,(a,n) in enumerate(zip([-60,-30,0,30,60],['SPARE','M4','M5','M6','CHECK'])):
 c.saveState();c.rotate(a);c.setDash(2,1);c.line(0,0,0,-86);c.setDash();c.translate(0,-109)
 c.setFillColor(HexColor('#e1f3f0' if i in [1,2,3] else '#fce7c7'));c.rect(-22,-22,44,44,fill=1)
 c.rect(-19,-19,38,38);c.line(-2,0,2,0);c.line(0,-2,0,2)
 label(0,7,n,5,'Helvetica-Bold');label(0,-10,('%+d deg'%a if a else '0 deg'),3.6)
 c.restoreState()
label(0,-149,'FRONT EDGE    /    Tape the boxes temporarily. Adjust after testing actual drops.',3.6,'Helvetica-Bold')
c.line(-125,-153,-75,-153);c.line(-125,-155,-125,-151);c.line(-75,-155,-75,-151);label(-100,-150,'50 mm',3)
c.save()
