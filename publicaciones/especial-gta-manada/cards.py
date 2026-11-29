from scene import *
from hud import *

W, H = 1080, 1350
WA = "📲 Consultas por WhatsApp: +56 9 6190 7601"

def bg_card(accent):
    return f'''<div class="abs" style="inset:0;background:
      radial-gradient(ellipse at 70% 60%,{accent}55,transparent 60%),
      linear-gradient(160deg,#1b0b3a 0%,#4a1460 45%,#c2385f 80%,#ff8a3d 100%)"></div>
      <div class="abs" style="inset:0;background:repeating-linear-gradient(-30deg,rgba(255,255,255,.035) 0 18px,transparent 18px 46px)"></div>'''

def bar(label, val, color):
    return f'''<div style="margin:0 0 16px">
      <div style="display:flex;justify-content:space-between;font-family:Anton;font-size:30px;color:#fff;letter-spacing:1px">
        <span>{label}</span><span style="color:{color}">{val}</span></div>
      <div style="height:20px;background:#000a;border:3px solid #000;border-radius:4px;overflow:hidden">
        <div style="width:{val}%;height:100%;background:linear-gradient(90deg,{color},#fff8 140%)"></div></div></div>'''

def card(n, img, iw, ix, iy, name, role, color, ficha, stats, skill, out, extra=""):
    st = "".join(bar(l, v, color) for l, v in stats)
    html = page(W, H, bg_card(color) + f'''
      <div class="abs" style="left:40px;top:40px;font-family:Bangers;font-size:40px;color:#fff;letter-spacing:2px;{STROKE.format(w=6)}">
        ELIGE TU PERSONAJE <span style="color:{color}">{n}/3</span></div>
      <img src="{b64(img)}" style="position:absolute;left:{ix}px;top:{iy}px;width:{iw}px;filter:drop-shadow(0 0 30px {color}88) drop-shadow(0 20px 30px #000a)">
      {extra}
      <div class="abs" style="left:40px;top:120px;width:470px">
        <div style="font-family:Anton;font-size:150px;line-height:.95;color:{color};{STROKE.format(w=12)}text-shadow:0 7px 0 #000">{name}</div>
        <div style="display:inline-block;background:#000;padding:6px 18px;font-family:Bangers;font-size:46px;color:#fff;letter-spacing:2px">{role}</div>
        <div style="font-family:Pop;font-size:26px;color:#fff;margin-top:16px;line-height:1.3;{STROKE.format(w=5)}">{ficha}</div>
      </div>
      <div class="abs" style="left:40px;bottom:40px;width:520px;background:#000b;border:4px solid {color};border-radius:10px;padding:24px 26px 12px">
        {st}
        <div style="font-family:Bangers;font-size:30px;color:{color};letter-spacing:1px;margin-top:4px">HABILIDAD ESPECIAL</div>
        <div style="font-family:Pop;font-size:27px;color:#fff;line-height:1.25;margin-bottom:12px">{skill}</div>
      </div>
      <div class="abs" style="right:36px;bottom:36px;font-family:Inter;font-size:22px;color:#fffc;letter-spacing:2px">@TEAMFSBULL_KENNELCLUB</div>
    ''')
    render(html, out, W, H)

# Fuentes completas para las cartas (recortes de las fichas originales)
card(1, "c_ragnar.png", 560, 500, 420, "RAGNAR", "EL JEFE", "#ffd23f",
     "American Bully XL merle<br>Registro ABKC · 60 kg de disciplina",
     [("FUERZA", 99), ("CARISMA", 90), ("HAMBRE", 100), ("PACIENCIA EN EL TACO", 20)],
     "Escucha la bolsa de comida desde 3 cuadras.", "slide_02.png")
card(2, "cut_bella.png", 560, 500, 300, "BELLA", "LA MODELO", "#ff7ad9",
     "American Bully merle blanco y negro<br>Ojos celestes · Registro ABKC",
     [("POSE", 100), ("CALMA", 92), ("SELFIES", 99), ("GANAS DE BAÑARSE", 5)],
     "Una mirada y consigue premios gratis.", "slide_03.png")
card(3, "cut_kopito.png", 620, 470, 330, "KOPITO", "LA NOVATA", "#7fd6ff",
     "American Bully, 7 meses<br>Blanca de ojos celestes",
     [("ENERGÍA", 100), ("TRAVESURAS", 98), ("OBEDIENCIA", 60), ("ROBO DE ZAPATILLAS", 95)],
     "Hace desaparecer calcetines (en entrenamiento).", "slide_04.png")

# Lámina 5: dato + CTA
html = page(W, H, bg_card("#7ee36b") + f'''
  <div class="abs" style="left:0;right:0;top:70px;text-align:center">
    <div style="font-family:Anton;font-size:120px;color:#7ee36b;{STROKE.format(w=10)}text-shadow:0 6px 0 #000;line-height:1">MISIÓN CUMPLIDA</div>
    <div style="font-family:Bangers;font-size:52px;color:#fff;{STROKE.format(w=6)}">+100 RESPETO</div>
  </div>
  <div class="abs" style="left:60px;right:60px;top:330px;background:#000c;border-left:12px solid #ffd23f;border-radius:8px;padding:34px 38px">
    <div style="font-family:Bangers;font-size:50px;color:#ffd23f;letter-spacing:2px">DATO TEAMFS</div>
    <div style="font-family:Pop;font-size:36px;color:#fff;line-height:1.32;margin-top:8px">
      El descapotable es solo del videojuego. En la vida real tu perro viaja con <span style="color:#ffd23f">arnés de seguridad
      enganchado al cinturón</span> o en <span style="color:#ffd23f">caja de transporte</span>, nunca suelto ni asomado.</div>
    <div style="font-family:Pop;font-size:30px;color:#fffc;line-height:1.32;margin-top:16px">
      En un frenazo fuerte, un perro suelto sale disparado con una fuerza de muchas veces su peso: un riesgo para él y para todos en el auto.</div>
  </div>
  <div class="abs" style="left:60px;right:60px;top:900px;text-align:center">
    <div style="font-family:Anton;font-size:64px;color:#fff;{STROKE.format(w=8)};line-height:1.1">¿QUIÉN ERES TÚ EN LA MANADA?</div>
    <div style="font-family:Pop;font-size:36px;color:#fff;{STROKE.format(w=6)};margin-top:12px">Comenta <span style="color:#ffd23f">JEFE</span>, <span style="color:#ff7ad9">MODELO</span> o <span style="color:#7fd6ff">NOVATA</span></div>
    <div style="font-family:Pop;font-size:30px;color:#fff;{STROKE.format(w=5)};margin-top:26px">Síguenos para el capítulo 2<br>Consultas por WhatsApp: +56 9 6190 7601</div>
  </div>
''')
render(html, "slide_05.png", W, H)
print("ok")
