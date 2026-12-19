from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parents[1])
c=Canvas('Trial41_Guide.pdf',pagesize=(610,800))
def label(x,y,s,size=11,col='#123047',bold=False):
 c.setFont('Helvetica-Bold' if bold else 'Helvetica',size);c.setFillColor(HexColor(col));c.drawString(x,y,s)
def page(i,title,im,lines):
 label(30,761,'TEAM 41     /     TRIAL 4.1                                          M4     M5     M6                       0'+str(i),11,'#08726c',True)
 label(30,714,title,25,bold=True)
 c.drawImage(im+'.jpg',30,285,550,401,preserveAspectRatio=True)
 for j,(a,b) in enumerate(lines):
  label(30,249-j*56,a,13,'#086e6b',True);label(30,230-j*56,b)
 label(30,16,'Dimensions in mm    /    Reference view only    /    See ASSEMBLY.txt for assembly',9);c.showPage()
page(1,'Trial 4.1   /   Five open boxes','full',[
 ('Laser cut each DXF once on 3 mm clear acrylic','Use all three sheets for a new build. Sheet 3 includes the boxes, hopper and tube.'),
 ('3D print T41_Feed_2mm.stl and T41_Chute_2mm.stl once each','Both layouts are unchanged from Trial 4. Keep flat at 100% scale. Check slicer time.'),
 ('Keep the nine extra parts on sheet 3','37-40 form the hopper, 41 supports it and 42-45 form the square drop tube.'),
 ('Open Trial41.step in Fusion','Trial41_Flat.stp is an alternative import. Keep both STEP files out of the print queue.')])
page(2,'Sheet 3   /   Box parts on the left','bins',[
 ('From left to right    /    Spare     M4     M5     M6     Check','All five boxes are identical. Use the spare for overflow and Check for uncertain readings.'),
 ('Each box uses five acrylic pieces','Set two 44 x 29 walls on opposite edges of a 44 x 44 floor. Fit 38 x 29 ends between.'),
 ('Outer dimensions 44 x 44 x 32 mm    /    Opening 38 x 38 mm','Tape the boxes in place temporarily using the full-size placement template.'),
 ('Start at -60, -30, 0, +30 and +60 degrees from straight ahead','Calibrate each angle using actual nuts before fixing the box positions.')])
page(3,'Feed and inspection','head',[('12.3 mm pocket on a 40 mm radius','Place the high-clearance cheek on the right. Rotate clockwise from above.'),('5.5 mm from the stationary deck','This leaves 2.5 above a 3 mm disc. Test both a single M6 and a double M4 stack.'),('Observe ten or more slow cycles before loading the hopper','Check for tilted nuts, two feeds, rim catches and motor overrun. Stop if binding occurs.'),('Camera aperture diameter 12','Centre the lens over the closed shutter. Adjust the pads to set focus.')])
page(4,'Motor and laminated hub','motor',[('Use one matching column of hub parts','Trial-fit individual rings first. Each selected set has four rings and a flange.'),('Align the flats during bonding','Keep the bore clear. The flange sits above the wheel. Avoid glue on moving joints.'),('Check the motor against its reference envelope','The photo gives approximate dimensions. Shift the strap plate before fixing it.'),('Proof test','Rotate by hand. Check for drag and axial lift before coupling the powered motor.')])
page(5,'Upper electronics panel','rear',[('Module blocks show reserved space','Tie the modules directly to the panel with insulating spacers for the temporary build.'),('Optional 140 x 100 custom PCB','Four holes on a 128 x 88 pattern. The assembly contains a mechanical placeholder.'),('Check jack, board, lens and motor measurements','Actual purchased components and electrical connections have not been verified.'),('Scope','Empty CAD checks cover chute and shutter travel. Test actual feed and fit on site.')])
page(6,'Acrylic hopper   /   37 to 41','hopper',[
 ('Seat 41 on the printed throat','Line up the 30 x 20 opening. The 46 mm edge of the support runs left to right.'),
 ('Wide panels 37 and 38 face front and rear','Place 39 and 40 between them. Narrow ends down. Tape all four outside seams first.'),
 ('Check the inner opening before bonding','Aim for 90 x 75 at the mouth and 30 x 20 at the outlet. The vertical rise is 38.'),
 ('Seal small wedge gaps from the outside','Use acrylic-compatible gap-filling adhesive. Keep the inner path and moving disc clear.')])
page(7,'Square drop tube   /   42 to 45','tube',[
 ('Stand all four walls 28 mm tall','Front and back are 36 mm wide. The two 30 mm side walls fit between them.'),
 ('Check the finished tube','Use a square to check 36 x 36 outside and 30 x 30 clear inside. Keep the bore smooth.'),
 ('Bond the tube under plate 06','Centre it on the round opening. Keep the servo horn and gate free.'),
 ('Test with the machine off','Sweep the chute and check for contact before powering it. Try one nut at a time.')])
c.save()
