"""Build printable, linked résumés. Requires ReportLab and DejaVu Sans."""
import os
from portfolio import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
fonts=Path(os.getenv('DEJAVU_DIR','/usr/share/fonts/truetype/dejavu'))
for name,file in [('R','DejaVuSans.ttf'),('B','DejaVuSans-Bold.ttf')]:
 fm.registerFont(TTFont(name,str(fonts/file)))
W,H=A4
black='#151626';grey='#444758'
def make(i,l):
 def tr(a,b):return (a,b)[l]
 color=colors[i];cv=Canvas(str(root/pdf(i,l).lstrip('/')),pagesize=A4,invariant=True)
 cv.setAuthor(names[l]);cv.setTitle(names[l]+' — '+titles[i][l])
 def text(x,y,s,size=10,font='R',ink=black,link=None):
  assert x+fm.stringWidth(s,font,size)<W-20,(s,x,y)
  cv.setFillColor(HexColor(ink));cv.setFont(font,size);cv.drawString(x,H-y,s)
  if link:cv.linkURL(link,(x,H-y-3,x+fm.stringWidth(s,font,size),H-y+size),relative=0)
 def para(x,y,s,width,size=10):
  for row in simpleSplit(s,'R',size,width):
   text(x,y,row,size,ink=grey);y+=size*1.4
  return y
 def section(y,title):
  cv.setStrokeColor(HexColor('#dadce6'));cv.line(36,H-y+15,W-36,H-y+15)
  text(36,y+6,title,13,'B',color);return y+28
 cv.setFillColor(HexColor(color));cv.rect(0,H-7,W,7,fill=1,stroke=0)
 text(36,48,names[l],23,'B')
 text(36,72,titles[i][l],14,'B',color)
 text(435,45,tr('Уфа · Удалённо','Ufa · Remote'),10,'R',grey)
 text(36,99,'dioniday@internet.ru',10,'R',black,'mailto:dioniday@internet.ru')
 text(164,99,'+7 (996) 403-56-64',10,'R',black,'tel:+79964035664')
 text(295,99,'@Dioniday',10,'B',color,tg)
 # All links below resolve even when the redesign is still in review.
 text(400,99,'dioniday.dev',10,'B',color,origin+'/')
 y=para(36,126,summaries[i][l],520,10.5)
 gap=0 if not i else 13
 y=section(y+13+gap,tr('Избранные проекты','Selected projects'))
 for n in (order[i] if i else [0,2,4]):
  name,desc,img,href,tag,groups=works[n]
  link=href if href.startswith('http') else (origin+href if href[0]=='/' else None)
  text(36,y,name[l],10.4,'B',color if link else black,link)
  text(260,y,tag,9,'R',grey)
  y=para(36,y+15,desc[l],521,9.6)+9+gap/3
 y=section(y+10+gap,tr('Опыт работы','Work experience'))
 for n in (experience[i] if i else [0,1,2,4]):
  period,role,employer,detail=jobs[n]
  text(36,y,period[l],8.8,'R',grey);text(171,y,role[l],10.2,'B')
  text(171,y+14,employer[l],9.2,'B',color)
  y=para(171,y+28,detail[l],388,9.2)+9+gap/3
 y=section(y+9+gap,tr('Инструменты','Tools'))
 y=para(36,y,skills[i],522,9.7)
 y=section(y+12+gap,tr('Образование','Education'))
 for n,e in enumerate(education):
  text(36,y,e[0] if n<2 or not l else 'UKRTB',9.5,'B',grey)
  y=para(101,y,e[l+1],453,9.5)+3
 assert y<801,(i,l,y)
 print(pdf(i,l),round(y))
 cv.setStrokeColor(HexColor('#dadce6'));cv.line(36,55,W-36,55)
 text(36,807,'GitHub',10,'B',color,github);text(120,807,'Behance',10,'B',color,behance)
 for x,label,ref in [(216,tr('Шоурил','Showreel'),'/assets/video/showreel.mp4'),(335,tr('Портфолио','Portfolio'),'/#works'),(460,tr('Демо Help Desk','Help Desk demo'),'/helpdesk/demo/')]:
  text(x,807,label,10,'B',color,origin+ref)
 cv.save()
if __name__=='__main__':
 for i in range(4):
  for l in (0,1):make(i,l)
