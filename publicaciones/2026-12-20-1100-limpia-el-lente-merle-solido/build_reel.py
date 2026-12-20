import sys,os,subprocess
sys.path.insert(0,'/home/claude/teamfs-media/tools')
os.chdir('/home/claude/teamfs-media')
import make_reel as m
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
D='publicaciones/2026-12-20-1100-limpia-el-lente-merle-solido'
T='/home/claude/work/tmp1100'
V='/home/claude/work/drv/v.mp4'
def overlay(text,sub,path,ty=1330,size=84):
    im=Image.new("RGBA",(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((60,90),"TEAMFS KENNEL CLUB",font=ImageFont.truetype(m.IB,32),fill=(255,255,255),stroke_width=4,stroke_fill=(0,0,0))
    y=m.stroke_text(d,ty,text,ImageFont.truetype(m.P,size),int(size*1.18))
    if sub: m.stroke_text(d,y+20,sub,ImageFont.truetype(m.IB,58),70,(242,201,76))
    im.save(path)
segs=[
 ("vb",0.3,2.6,"Espera… déjame limpiar el lente","12 cachorros: ¿cuántos merle ves?"),
 ("v",2.4,2.6,"¡AHORA SÍ!","Los 12 de Ragnar × Dakota · día 13"),
 ("v",0.5,3.0,"TEAM MERLE","Manchas tipo mármol, herencia de papá Ragnar"),
 ("v",9.0,3.0,"TEAM SÓLIDO","Un solo color parejo de punta a cola"),
 ("p",0,3.4,"¿Por qué salen de los dos?","Merle × sólido: cerca de la mitad puede salir merle"),
 ("v",13.6,4.0,"Dato TeamFS","El merle es un patrón, no otra raza. Un criador serio NUNCA cruza merle × merle: riesgo de sordera y problemas de vista"),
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
        img=m.frame({"photo":"marca/fichas/ragnar_dakota.jpg","fit":"contain","text":t,"sub":s,"size":80});p=f"{T}/p{i}.png";img.save(p)
        subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-t",str(dur),"-i",p,"-vf","zoompan=z='min(1+0.0015*on,1.08)':d=1:s=1080x1920:fps=30,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","21",out],check=True)
    files.append(out)
e=m.endcard({"title":"¿Team MERLE o team SÓLIDO? Comenta y síguenos: mañana, semana 2","sub":"American Bully ABKC · Cane Corso KCC"});ep=f"{T}/end.png";e.save(ep)
subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-t","2.8","-i",ep,"-vf","fps=30,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","21",f"{T}/s9.mp4"],check=True);files.append(f"{T}/s9.mp4")
open(f"{T}/list.txt","w").write("".join(f"file '{f}'\n" for f in files))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{T}/list.txt","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-c:v","libx264","-preset","veryfast","-crf","25","-pix_fmt","yuv420p","-c:a","aac","-b:a","96k","-movflags","+faststart",f"{D}/reel.mp4"],check=True)
for j,t in enumerate([1.2,3.6,6.5,9.5,12.5,15.5,19.0]):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"{D}/reel.mp4","-frames:v","1","-vf","scale=540:-1","-q:v","4",f"{D}/thumb_{j+1:02d}.jpg"],check=True)
