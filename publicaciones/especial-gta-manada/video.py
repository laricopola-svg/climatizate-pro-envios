"""Reel 9:16 'BULLY CITY' (20 s, 30 fps)."""
import subprocess, math
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from scene import *
from hud import *

W, H, FPS, DUR = 1080, 1920, 30, 20.0
HOR = 1280
CW, CHH, CAR_Y = 1040, 560, 230   # lienzo del auto y posición del auto dentro
CAR_TOP = 1420 - (CAR_Y + 314)     # para que las ruedas toquen y=1420
CAR_X = 20

def layer(name, html, w, h, transparent=True):
    render(page(w, h, html), name, w, h, transparent)
    return Image.open(D / name).convert("RGBA")

print("render capas...")
BGW = 2700
bg = layer("v_bg.png", f'<div class="abs">{background(BGW, H, HOR)}</div>', BGW, H, False).convert("RGB")
car = layer("v_car.png", car_layer_html(CW, CHH, 20, CAR_Y), CW, CHH)
hud_drive = layer("v_hud.png", title(250, 150) + top_hud(36, 60) + minimap(34, 60, 190), W, H)
grade = layer("v_grade.png", '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 55%,transparent 55%,rgba(0,0,0,.55))"></div>', W, H)

def sub_layer(name, html):
    return layer(name, subtitle(html, bottom=300, size=44, left=80), W, H)

sub1 = sub_layer("v_sub1.png", '<span style="color:#ffd23f">RAGNAR:</span> Súbanse, que el asado de fin de año no se come solo.')
sub2 = sub_layer("v_sub2.png", '<span style="color:#7fd6ff">KOPITO:</span> ¿Ya llegamos? ¿Ya llegamos? ¿Ya llegamos?')
sub3 = sub_layer("v_sub3.png", '<span style="color:#ff7ad9">BELLA:</span> Kopito… es la quinta vez.')

def intro_card(name, role, color, line):
    return layer(f"v_int_{name}.png", f'''
      <div class="abs" style="left:0;right:0;bottom:330px;text-align:left;padding-left:70px">
        <div style="font-family:Anton;font-size:210px;line-height:.9;color:{color};{STROKE.format(w=16)}text-shadow:0 10px 0 #000">{name}</div>
        <div style="display:inline-block;background:#000;padding:8px 26px;font-family:Bangers;font-size:70px;color:#fff;letter-spacing:3px">{role}</div>
        <div style="font-family:Pop;font-size:42px;color:#fff;margin-top:18px;{STROKE.format(w=7)}">{line}</div>
      </div>''', W, H)

cards = [
    (intro_card("RAGNAR", "EL JEFE", "#ffd23f", "American Bully XL · 60 kg de disciplina"), (CAR_X + 20 + 390 + 140, CAR_TOP + CAR_Y - 90), 2.3),
    (intro_card("BELLA", "LA MODELO", "#ff7ad9", "Merle blanco y negro · ojos celestes"), (CAR_X + 20 + 610 + 132, CAR_TOP + CAR_Y - 110), 2.4),
    (intro_card("KOPITO", "LA NOVATA", "#7fd6ff", "7 meses · experta en robar zapatillas"), (CAR_X + 20 + 790 + 97, CAR_TOP + CAR_Y - 40), 2.6),
]

loading = layer("v_load.png", f'''
  <div class="abs" style="inset:0;background:linear-gradient(180deg,#12061f,#3b0f4a 60%,#7a1f4f)"></div>
  {title(560, 170)}
  <div class="abs" style="left:0;right:0;top:1080px;text-align:center;font-family:Pop;font-size:56px;color:#fff;{STROKE.format(w=8)}line-height:1.25">
    Si nuestra manada<br>fuera un <span style="color:#ffd23f">videojuego</span>…</div>
  <div class="abs" style="right:60px;bottom:120px;font-family:Bangers;font-size:54px;color:#fff;letter-spacing:3px">CARGANDO</div>
''', W, H, False).convert("RGB")
mission = layer("v_mission.png", big_banner("MISIÓN CUMPLIDA", "#7ee36b", 620, 150, "+100 RESPETO · LLEGARON AL ASADO"), W, H)
endcard = layer("v_end.png", f'''
  <div class="abs" style="inset:0;background:linear-gradient(170deg,#1b0b3a 0%,#4a1460 45%,#c2385f 85%,#ff8a3d 100%)"></div>
  <div class="abs" style="left:60px;right:60px;top:200px;background:#000c;border-left:14px solid #ffd23f;border-radius:10px;padding:44px 46px">
    <div style="font-family:Bangers;font-size:66px;color:#ffd23f;letter-spacing:2px">DATO TEAMFS</div>
    <div style="font-family:Pop;font-size:48px;color:#fff;line-height:1.3;margin-top:10px">El descapotable es solo del juego.<br>En la vida real, tu perro viaja con
      <span style="color:#ffd23f">arnés de seguridad</span> o en <span style="color:#ffd23f">caja de transporte</span>. Nunca suelto ni asomado.</div>
  </div>
  <div class="abs" style="left:50px;right:50px;top:1040px;text-align:center">
    <div style="font-family:Anton;font-size:100px;line-height:1.05;color:#fff;{STROKE.format(w=10)}">¿QUIÉN ERES TÚ<br>EN LA MANADA?</div>
    <div style="font-family:Pop;font-size:50px;color:#fff;{STROKE.format(w=7)};margin-top:20px">Comenta <span style="color:#ffd23f">JEFE</span>, <span style="color:#ff7ad9">MODELO</span> o <span style="color:#7fd6ff">NOVATA</span></div>
    <div style="font-family:Bangers;font-size:64px;color:#7ee36b;{STROKE.format(w=7)};margin-top:50px;letter-spacing:2px">SÍGUENOS PARA EL CAPÍTULO 2</div>
    <div style="font-family:Inter;font-size:34px;color:#fffd;margin-top:20px;letter-spacing:2px">@TEAMFSBULL_KENNELCLUB</div>
  </div>''', W, H, False).convert("RGB")

def ease_out(x): return 1 - (1 - x) ** 3
B = 60 / 94

def drive_frame(t, car_x=None, hud=True):
    off = int((t * 170) % (BGW - W))
    fr = bg.crop((off, 0, off + W, H)).convert("RGBA")
    if car_x is None: car_x = CAR_X
    # rebote lowrider (hidráulica) en cada negra, salto grande cada 2 compases
    beat = (t - 2.2) / B
    hop = 6 * abs(math.sin(math.pi * beat))
    if (beat % 8) > 7: hop += 40 * math.sin(math.pi * ((beat % 8) - 7))
    fr.alpha_composite(car, (int(car_x), int(CAR_TOP - hop)))
    fr.alpha_composite(grade)
    if hud: fr.alpha_composite(hud_drive)
    return fr

def zoom(img, cx, cy, z):
    w, h = W / z, H / z
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h * .42, 0), H - h)
    return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.LANCZOS)

T_LOAD, T_ARR, T_INT, T_INT_END, T_MC, T_END = 2.2, 3.6, 7.2, 12.0, 14.4, 16.6
INT_LEN = (T_INT_END - T_INT) / 3

proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                         "-i", "-", "-i", str(D / "beat.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                         str(D / "reel.mp4")], stdin=subprocess.PIPE)
frozen = None
for i in range(int(DUR * FPS)):
    t = i / FPS
    if t < T_LOAD:
        fr = loading.copy().convert("RGBA")
        dots = "." * (int(t * 3) % 4)
        bar_w = int(900 * t / T_LOAD)
        from PIL import ImageDraw
        d = ImageDraw.Draw(fr)
        d.rectangle((90, 1780, 990, 1800), fill=(0, 0, 0, 200)); d.rectangle((90, 1780, 90 + bar_w, 1800), fill=(255, 210, 63, 255))
        z = 1 + .04 * t / T_LOAD
        fr = zoom(fr, W / 2, H / 2, z)
    elif t < T_INT:
        if t < T_ARR:
            k = ease_out((t - T_LOAD) / (T_ARR - T_LOAD))
            cx = -CW + (CAR_X + CW) * k
        else:
            cx = CAR_X
        fr = drive_frame(t, cx)
        if t >= T_ARR + .2: fr.alpha_composite(sub1)
        if t < T_LOAD + .12:  # destello de transición
            fr = Image.blend(fr.convert("RGB"), Image.new("RGB", (W, H), "white"), 1 - (t - T_LOAD) / .12).convert("RGBA")
    elif t < T_INT_END:
        idx = int((t - T_INT) // INT_LEN); lt = (t - T_INT) - idx * INT_LEN
        if frozen is None or frozen[0] != idx:
            base = drive_frame(T_INT + idx * .01, hud=False)
            frozen = (idx, base)
        card, (cx, cy), zmax = cards[idx]
        z = 1 + (zmax - 1) * ease_out(min(1, lt / .35)) + .05 * lt
        img = zoom(frozen[1], cx, cy, z)
        img = ImageEnhance.Contrast(ImageEnhance.Color(img).enhance(1.15)).enhance(1.08).convert("RGBA")
        # golpe del nombre: escala de 1.25 a 1
        s = 1 + .25 * max(0, 1 - lt / .18)
        if s != 1:
            cw = card.resize((int(W * s), int(H * s)))
            c2 = Image.new("RGBA", (W, H)); c2.alpha_composite(cw, (int((W - cw.width) / 2), int((H - cw.height) * .75)))
        else:
            c2 = card
        img.alpha_composite(c2)
        if lt < .08:
            img = Image.blend(img.convert("RGB"), Image.new("RGB", (W, H), "white"), .7 * (1 - lt / .08)).convert("RGBA")
        fr = img
    elif t < T_END:
        fr = drive_frame(t)
        if t < T_MC:
            fr.alpha_composite(sub2 if t < T_INT_END + 1.3 else sub3)
        else:
            lt = t - T_MC
            s = 1 + .3 * max(0, 1 - lt / .2)
            m = mission if s == 1 else mission.resize((int(W * s), int(H * s)))
            fr.alpha_composite(m, (int((W - m.width) / 2), int((H - m.height) / 2)))
    else:
        lt = t - T_END
        fr = endcard.copy().convert("RGBA")
        if lt < .3:
            prev = drive_frame(t)
            fr = Image.blend(prev.convert("RGB"), fr.convert("RGB"), lt / .3).convert("RGBA")
    proc.stdin.write(fr.convert("RGB").tobytes())
proc.stdin.close(); proc.wait()
print("reel.mp4 listo")
