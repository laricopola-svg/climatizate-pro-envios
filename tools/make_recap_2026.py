import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/teamfs-media'; P=R+'/publicaciones'
OUT=P+'/2026-12-26-2030-resumen-2026-guardianes/src'; os.makedirs(OUT,exist_ok=True)
NAVY=(14,27,58); GOLD=(244,196,48); RED=(214,40,57)
font=lambda s:ImageFont.truetype(R+'/fonts/'+[f for f in os.listdir(R+'/fonts') if 'Poppins' in f and 'Bold' in f][0],s)
caps={'27':'2026-12-11-1500-pelu-guardianes','29':'2026-12-14-2030-queen-incognito-guardianes','31':'2026-12-16-2030-queen-auto-guardianes','36':'2026-12-21-1500-cables-ventilador-guardianes','39':'2026-12-24-1500-piscina-navidad-guardianes','40':'2026-12-25-1500-foto-navidad-guardianes'}
def mini(c):
    d=P+'/'+caps[c]; f=sorted([x for x in os.listdir(d) if x.endswith('.jpg')])[0]
    return Image.open(d+'/'+f).convert('RGB')
def bg():
    im=Image.new('RGB',(1080,1350),NAVY); dr=ImageDraw.Draw(im)
    for i in range(0,1350,6): dr.line([(0,i),(1080,i)],fill=(14+i//60,27+i//50,58+i//30))
    return im
def card(im,m,w,cx,cy,ang,label):
    h=int(m.height*w/m.width); m=m.resize((w,h),Image.LANCZOS)
    c=Image.new('RGBA',(w+24,h+24),(255,255,255,255)); c.paste(m,(12,12))
    dr=ImageDraw.Draw(c); fo=font(30); tw=dr.textlength(label,font=fo)
    dr.rounded_rectangle([12,12,12+tw+30,58],12,fill=RED); dr.text((27,14),label,font=fo,fill='white')
    c=c.rotate(ang,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',c.size,(0,0,0,0)); sh.paste((0,0,0,140),mask=c.split()[3]); sh=sh.filter(ImageFilter.GaussianBlur(14))
    x,y=cx-c.width//2,cy-c.height//2
    im.paste(sh,(x+10,y+16),sh); im.paste(c,(x,y),c)
def tag(im):
    dr=ImageDraw.Draw(im); fo=font(26); t='Ilustración IA'; tw=dr.textlength(t,font=fo)
    dr.rounded_rectangle([1080-60-tw-24,112,1080-60,154],10,fill=(0,0,0)); dr.text((1080-60-tw-12,116),t,font=fo,fill='white')
# cover collage
im=bg()
for c,(x,y,a) in zip(['27','40','36','29','31','39'],[(230,300,8),(540,260,-4),(850,300,-9),(300,500,-6),(780,500,7),(540,470,2)]):
    card(im,mini(c),300,x,y,a,'Cap. '+c)
tag(im); im.save(OUT+'/cover.jpg',quality=92)
for c,a in [('29',-3),('31',3),('36',-2),('39',2)]:
    im=bg(); card(im,mini(c),560,540,470,a,'Cap. '+c); tag(im); im.save(OUT+f'/cap{c}.jpg',quality=92)
