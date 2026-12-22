import sys,os,subprocess
sys.path.insert(0,'/home/claude/teamfs-media/tools')
os.chdir('/home/claude/teamfs-media')
import make_reel as m
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
D='publicaciones/2026-12-22-1100-lista-de-espera-camada'
T='/home/claude/work/t1100'
V='/home/claude/work/drv/v.mp4'
def overlay(text,sub,path,ty=1330,size=84):
    im=Image.new("RGBA",(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((60,90),"TEAMFS KENNEL CLUB",font=ImageFont.truetype(m.IB,32),fill=(255,255,255),stroke_width=4,stroke_fill=(0,0,0))
    y=m.stroke_text(d,ty,text,ImageFont.truetype(m.P,size),int(size*1.18))
    if sub: m.stroke_text(d,y+20,sub,ImageFont.truetype(m.IB,58),70,(242,201,76))
    im.save(path)
segs=[
 ("vb",1.0,2.4,"¿Quieres uno de los 12?","Así funciona la lista de espera, en 4 pasos"),
 ("v",4.0,3.0,"PASO 1 · Escríbenos","WhatsApp o DM: cuéntanos de tu casa, tu familia y tu tiempo"),
 ("p",0,3.2,"PASO 2 · Conoce a los papás","Ragnar × Dakota con registro ABKC. Pídelo siempre"),
 ("v",7.0,3.2,"PASO 3 · Míralos crecer","Fotos y videos cada semana hasta la entrega"),
 ("v",12.3,3.4,"PASO 4 · Entrega responsable","Desde las 8 semanas y con su carnet veterinario al día"),
 ("v",14.2,4.2,"Dato TeamFS","Un cachorro no se elige por foto ni con apuro: se elige por temperamento y se va a casa cuando está listo"),
]
files=[]
for i,(k,ss,dur,t,s) in enumerate(segs):
    out=f"{T}/s{i}.mp4"
    if k in("v","vb"):
        ov=f"{T}/ov{i}.png";overlay(t,s,ov,ty=1330, size=80 if len(t)>20 else 96)
        fgb=",boxblur=22:4" if k=="vb" else ""
        fc=("[0:v]split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];"
            f"[b]scale=1080:-2{fgb}[fg];[bg][fg]overlay=0:(H-h)/2-120[c];[c][1:v]overlay=0:0,fps=30,format=yuv420p[o]")
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(dur),"-i",V,"-i",ov,"-filter_complex",fc,"-map","[o]","-an","-c:v","libx264","-preset","veryfast","-crf","21",out],check=True)
    else:
        img=m.frame({"photo":"publicaciones/2026-12-22-1100-lista-de-espera-camada/src_drive_dakota_cachorros.jpg","fit":"contain","text":t,"sub":s,"size":80});p=f"{T}/p{i}.png";img.save(p)
        subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-t",str(dur),"-i",p,"-vf","zoompan=z='min(1+0.0015*on,1.08)':d=1:s=1080x1920:fps=30,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","21",out],check=True)
    files.append(out)
e=m.endcard({"title":"Comenta YO y síguenos: el 24 revelamos los 12 nombres","sub":"American Bully ABKC · Cane Corso KCC"});ep=f"{T}/end.png";e.save(ep)
subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-t","2.8","-i",ep,"-vf","fps=30,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","21",f"{T}/s9.mp4"],check=True);files.append(f"{T}/s9.mp4")
open(f"{T}/list.txt","w").write("".join(f"file '{f}'\n" for f in files))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{T}/list.txt","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-c:v","libx264","-preset","veryfast","-crf","25","-pix_fmt","yuv420p","-c:a","aac","-b:a","96k","-movflags","+faststart",f"{D}/reel.mp4"],check=True)
for j,t in enumerate([1.2,3.8,6.5,9.5,12.8,16.5,20.5]):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"{D}/reel.mp4","-frames:v","1","-vf","scale=540:-1","-q:v","4",f"{D}/thumb_{j+1:02d}.jpg"],check=True)
