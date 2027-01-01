from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
out = Path(r'C:\Users\nijit\Documents\Codex\2026-12-19\help-me-complete-codex-activation-1\outputs\Workshop evidence\Codex Activation verified tools.png')
W,H=1400,900
im=Image.new('RGB',(W,H),'#f2f5f8'); d=ImageDraw.Draw(im)
fontdir=Path(r'C:\Windows\Fonts')
def font(name,size): return ImageFont.truetype(str(fontdir/name),size)
reg=font('segoeui.ttf',24); bold=font('segoeuib.ttf',24); title=font('segoeuib.ttf',48); small=font('segoeuib.ttf',18); label=font('segoeuib.ttf',17)
# card
d.rounded_rectangle((100,75,1300,825),radius=32,fill='white')
d.text((165,125),'CODEX ACTIVATION',font=small,fill='#087e75')
d.text((165,165),'Tool versions verified',font=title,fill='#142338')
d.text((165,230),'All required tools are available in this environment.',font=reg,fill='#627185')
# table
d.rounded_rectangle((165,300,1235,365),radius=14,fill='#eef3f7')
cols=[190,620,900]
for x,t in zip(cols,['TOOL','VERSION','STATUS']): d.text((x,321),t,font=label,fill='#506176')
rows=[('Node.js','v24.11.1'),('npm','11.6.2'),('Git','2.52.0.windows.1'),('Python','3.13.6')]
for i,(name,ver) in enumerate(rows):
 y=365+i*76
 if i<3: d.line((165,y+76,1235,y+76),fill='#e5ebf0',width=2)
 d.text((190,y+22),name,font=bold,fill='#142338'); d.text((620,y+22),ver,font=reg,fill='#142338')
 d.ellipse((900,y+30,916,y+46),fill='#10a37f'); d.text((930,y+19),'Ready',font=bold,fill='#087e75')
# environment section
d.rounded_rectangle((165,700,1235,780),radius=16,fill='#f7f9fb')
d.text((195,712),'OPERATING SYSTEM',font=label,fill='#6c7a8b'); d.text((195,740),'Windows 10  ·  build 26200',font=bold,fill='#142338')
d.text((700,712),'SHELL',font=label,fill='#6c7a8b'); d.text((700,740),'PowerShell 7.7.0  ·  Core',font=bold,fill='#142338')
im.save(out)
print(out)
