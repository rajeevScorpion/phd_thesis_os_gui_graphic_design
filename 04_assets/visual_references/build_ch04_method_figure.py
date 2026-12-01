"""Create the conceptual two-method diagram; no research data are plotted."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path(__file__).parent / 'ch04_two_method_design.png'
im = Image.new('RGB', (2000, 900), 'white')
draw = ImageDraw.Draw(im)
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 26)
bold = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 27)
boxes = [
 ((40,90,620,300),'METHOD 1: CASE SAMPLE',['Select and verify artefacts','Code individual visual features']),
 ((40,590,620,800),'METHOD 2: DECADE CONTEXT',['Group artefacts by decade','Examine within-period patterns']),
 ((720,90,1300,300),'SHARED MEDIA REGISTER',['One artefact, one identity','Trace overlap and uncertainty']),
 ((720,590,1300,800),'SEPARATE WINDOWS GUI LANE',['Version and screen evidence','Code comparable components']),
 ((1400,340,1960,550),'INTEGRATED COMPARISON',['Compare features and dates','Assess pathways and alternatives'])]
for (x1,y1,x2,y2),title,lines in boxes:
 draw.rounded_rectangle((x1,y1,x2,y2),radius=18,fill='#e9f1f8',outline='#244766',width=3)
 draw.text(((x1+x2)/2,y1+43),title,font=bold,fill='#162d42',anchor='mm')
 for j,line in enumerate(lines): draw.text(((x1+x2)/2,y1+103+j*42),line,font=font,fill='#162d42',anchor='mm')
def arrow(a,b):
 import math
 draw.line((a,b),fill='#466b87',width=5)
 ang=math.atan2(b[1]-a[1],b[0]-a[0]); size=18
 draw.polygon([b,(b[0]-size*math.cos(ang-.5),b[1]-size*math.sin(ang-.5)),(b[0]-size*math.cos(ang+.5),b[1]-size*math.sin(ang+.5))],fill='#466b87')
for a,b in [((620,195),(715,195)),((620,695),(715,230)),((1300,195),(1395,380)),((1300,695),(1395,510))]: arrow(a,b)
im.save(out)
print(out)
