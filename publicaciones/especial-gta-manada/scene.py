"""Escena estilo videojuego de mundo abierto: la manada TeamFS en un lowrider.
Uso: python3 scene.py  -> genera capas PNG y portada."""
import base64, sys, math, random
from pathlib import Path
from playwright.sync_api import sync_playwright

D = Path(__file__).parent

def b64(p):
    return "data:image/png;base64," + base64.b64encode((D / p).read_bytes()).decode()

def font(p):
    return "data:font/ttf;base64," + base64.b64encode((D / p).read_bytes()).decode()

FONTS = f"""
@font-face{{font-family:Anton;src:url({font('Anton-Regular.ttf')})}}
@font-face{{font-family:Bangers;src:url({font('Bangers-Regular.ttf')})}}
@font-face{{font-family:Pop;src:url({font('../teamfs-media/fonts/Poppins-Bold.ttf')})}}
@font-face{{font-family:Inter;src:url({font('../teamfs-media/fonts/Inter-ExtraBold.otf')})}}
"""

random.seed(7)

def skyline(w, base, h0, color):
    """Siluetas de edificios + torre alta (guiño a Santiago)."""
    parts = []
    x = 0
    while x < w:
        bw = random.randint(30, 80)
        bh = random.randint(int(h0*0.3), h0)
        parts.append(f'<rect x="{x}" y="{base-bh}" width="{bw}" height="{bh+2}" fill="{color}"/>')
        # ventanas encendidas
        for wy in range(base-bh+10, base-8, 14):
            for wx in range(x+6, x+bw-6, 12):
                if random.random() < .18:
                    parts.append(f'<rect x="{wx}" y="{wy}" width="4" height="6" fill="#ffcf7a" opacity=".55"/>')
        x += bw + random.randint(0, 6)
    return "".join(parts)

def palm(x, base, h, flip=1, color="#1a0b22"):
    trunk = f'<path d="M{x} {base} C {x+20*flip} {base-h*.4}, {x+10*flip} {base-h*.75}, {x+35*flip} {base-h}" stroke="{color}" stroke-width="{h*.045}" fill="none" stroke-linecap="round"/>'
    tx, ty = x+35*flip, base-h
    leaves = []
    for a in [-160, -130, -100, -70, -40, -15, 15, -190, 200]:
        r = math.radians(a)
        L = h*.42
        ex, ey = tx + L*math.cos(r), ty + L*math.sin(r) + L*.35
        cx, cy = tx + L*.5*math.cos(r), ty + L*.5*math.sin(r) - L*.25
        leaves.append(f'<path d="M{tx} {ty} Q {cx} {cy} {ex} {ey} Q {cx+8} {cy+18} {tx} {ty+6}Z" fill="{color}"/>')
    return trunk + "".join(leaves)

def background(w, h, horizon):
    sun_x = w*0.62
    sky = f'''
    <defs>
      <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#1b0b3a"/><stop offset=".35" stop-color="#5b1a6e"/>
        <stop offset=".62" stop-color="#d9406b"/><stop offset=".82" stop-color="#ff8a3d"/>
        <stop offset="1" stop-color="#ffc65c"/></linearGradient>
      <radialGradient id="sun" cx=".5" cy=".5" r=".5">
        <stop offset="0" stop-color="#fff3c4"/><stop offset=".55" stop-color="#ffd36b"/>
        <stop offset="1" stop-color="#ff9a3d" stop-opacity="0"/></radialGradient>
      <linearGradient id="road" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#3a2236"/><stop offset="1" stop-color="#120a14"/></linearGradient>
      <linearGradient id="haze" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#ff9a5a" stop-opacity="0"/><stop offset="1" stop-color="#ff9a5a" stop-opacity=".55"/></linearGradient>
    </defs>
    <rect width="{w}" height="{horizon}" fill="url(#sky)"/>
    <circle cx="{sun_x}" cy="{horizon-150}" r="330" fill="url(#sun)" opacity=".9"/>
    <circle cx="{sun_x}" cy="{horizon-150}" r="135" fill="#ffe7a0"/>
    '''
    # franjas de sol retro
    for i, yy in enumerate(range(int(horizon-150), int(horizon-15), 22)):
        sky += f'<rect x="{sun_x-140}" y="{yy}" width="280" height="{4+i*1.6}" fill="#e2566e" opacity=".85"/>'
    # cordillera con nieve
    pts = []
    random.seed(3)
    x = -20; pts.append(f"{x},{horizon}")
    while x < w+40:
        x += random.randint(70, 150)
        pts.append(f"{x},{horizon-random.randint(150, 290)}")
    pts.append(f"{w+40},{horizon}")
    andes = f'<polygon points="{" ".join(pts)}" fill="#6a2a6e" opacity=".9"/>'
    snow = ""
    for p in pts[1:-1]:
        px, py = map(float, p.split(","))
        snow += f'<polygon points="{px-38},{py+42} {px},{py} {px+40},{py+44} {px+16},{py+34} {px-6},{py+48}" fill="#ffd9e6" opacity=".75"/>'
    random.seed(11)
    city = skyline(w, horizon, 210, "#2a0f33")
    tower_x = w*0.30
    tower = (f'<polygon points="{tower_x},{horizon} {tower_x+14},{horizon-430} {tower_x+48},{horizon-445} '
             f'{tower_x+82},{horizon-430} {tower_x+96},{horizon} " fill="#24092c"/>'
             f'<rect x="{tower_x+44}" y="{horizon-480}" width="5" height="40" fill="#24092c"/>'
             f'<circle cx="{tower_x+46}" cy="{horizon-482}" r="5" fill="#ff3b3b"/>')
    haze = f'<rect y="{horizon-260}" width="{w}" height="260" fill="url(#haze)"/>'
    road = f'<rect y="{horizon}" width="{w}" height="{h-horizon}" fill="url(#road)"/>'
    # líneas de carretera + estelas de velocidad
    lines = ""
    for x0 in range(-40, w, 220):
        lines += f'<rect x="{x0}" y="{horizon+170}" width="120" height="10" fill="#ffd36b" opacity=".85"/>'
    for i in range(26):
        yy = random.randint(horizon+20, h-10); xx = random.randint(-100, w); ll = random.randint(120, 420)
        lines += f'<rect x="{xx}" y="{yy}" width="{ll}" height="2" fill="#ffb3a0" opacity="{random.uniform(.08,.3):.2f}"/>'
    curb = f'<rect y="{horizon}" width="{w}" height="14" fill="#2b1028"/>'
    palms = ""
    for px in range(60, w, 360):
        palms += palm(px, horizon+8, random.randint(380, 520), random.choice([-1, 1]))
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{sky}{andes}{snow}{haze}{tower}{city}{palms}{road}{curb}{lines}</svg>'

def wheel(cx, cy, r):
    spokes = "".join(
        f'<line x1="{cx}" y1="{cy}" x2="{cx + r*.62*math.cos(math.radians(a))}" y2="{cy + r*.62*math.sin(math.radians(a))}" stroke="#e8edf5" stroke-width="1.6"/>'
        for a in range(0, 360, 10))
    return f'''
    <circle cx="{cx}" cy="{cy}" r="{r}" fill="#0c0c0f"/>
    <circle cx="{cx}" cy="{cy}" r="{r*.78}" fill="#f4f1ea"/>
    <circle cx="{cx}" cy="{cy}" r="{r*.66}" fill="url(#chrome)"/>
    <g class="spin" style="transform-origin:{cx}px {cy}px">{spokes}</g>
    <circle cx="{cx}" cy="{cy}" r="{r*.16}" fill="url(#chrome)" stroke="#9aa4b5"/>
    <circle cx="{cx}" cy="{cy}" r="{r*.06}" fill="#c9a227"/>'''

def car_back():
    """Interior: respaldos de asientos (detrás de los perros)."""
    return '''<svg width="1000" height="320" viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
    <defs><linearGradient id="seat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6ea"/><stop offset="1" stop-color="#d8c7b0"/></linearGradient></defs>
    <rect x="395" y="70" width="210" height="70" rx="26" fill="url(#seat)" stroke="#b8a68e" stroke-width="3"/>
    <rect x="640" y="78" width="230" height="64" rx="26" fill="url(#seat)" stroke="#b8a68e" stroke-width="3"/>
    <path d="M420 80 v50 M470 76 v58 M520 76 v58 M570 80 v50 M670 86 v48 M720 82 v54 M770 82 v54 M820 86 v48" stroke="#c9b79e" stroke-width="3"/>
    </svg>'''

def car_front():
    return f'''<svg width="1000" height="320" viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <linearGradient id="paint" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#ff5a5f"/><stop offset=".18" stop-color="#ffd0c8"/><stop offset=".26" stop-color="#e3202f"/>
        <stop offset=".6" stop-color="#a50e1f"/><stop offset="1" stop-color="#4a0610"/></linearGradient>
      <linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#b9c3d1"/><stop offset=".55" stop-color="#5d6676"/><stop offset="1" stop-color="#e9eef5"/></linearGradient>
      <linearGradient id="glass" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stop-color="#bfe6ff" stop-opacity=".55"/><stop offset="1" stop-color="#ffd6f0" stop-opacity=".25"/></linearGradient>
      <radialGradient id="shadow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".75"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
    </defs>
    <ellipse cx="500" cy="292" rx="520" ry="26" fill="url(#shadow)"/>
    <!-- carrocería -->
    <path d="M28 168 C 30 140, 60 128, 120 124 L 330 118 L 400 120 L 880 116 C 930 112, 975 118, 988 132
             L 992 170 C 994 205, 985 236, 960 242 L 860 246 A 82 82 0 0 0 700 246 L 290 248 A 82 82 0 0 0 128 248
             L 50 246 C 32 238, 24 205, 28 168 Z" fill="url(#paint)" stroke="#2a0207" stroke-width="3"/>
    <!-- aleta trasera -->
    <path d="M840 118 L 990 104 L 988 134 C 960 124, 900 122, 840 124 Z" fill="#c4152a" stroke="#2a0207" stroke-width="2"/>
    <!-- brillo superior -->
    <path d="M60 140 C 200 128, 700 126, 960 126" stroke="#fff" stroke-width="4" opacity=".55" fill="none"/>
    <!-- moldura cromada lateral -->
    <path d="M40 182 L 980 176" stroke="url(#chrome)" stroke-width="9" stroke-linecap="round"/>
    <path d="M40 180 L 980 174" stroke="#fff" stroke-width="2" opacity=".8"/>
    <!-- borde puerta y manilla -->
    <path d="M405 124 L 400 244 M 640 122 L 642 246" stroke="#5c0712" stroke-width="2.5"/>
    <rect x="590" y="150" width="34" height="8" rx="4" fill="url(#chrome)"/>
    <!-- parachoques -->
    <rect x="12" y="200" width="70" height="20" rx="9" fill="url(#chrome)" stroke="#6b7484"/>
    <rect x="940" y="196" width="62" height="20" rx="9" fill="url(#chrome)" stroke="#6b7484"/>
    <!-- focos -->
    <ellipse cx="34" cy="160" rx="10" ry="16" fill="#fff8d6" stroke="url(#chrome)" stroke-width="4"/>
    <ellipse cx="984" cy="150" rx="7" ry="13" fill="#ff2a2a" stroke="url(#chrome)" stroke-width="3"/>
    <!-- parabrisas -->
    <path d="M330 120 L 372 30 L 392 30 L 360 120 Z" fill="url(#glass)" stroke="url(#chrome)" stroke-width="7" stroke-linejoin="round"/>
    <!-- llantas -->
    {wheel(209, 250, 64)}
    {wheel(780, 250, 64)}
    <!-- pinstripe dorado -->
    <path d="M120 212 C 300 206, 600 204, 900 206" stroke="#e8b84a" stroke-width="2.5" fill="none"/>
    <!-- patente -->
    <rect x="954" y="216" width="40" height="16" rx="2" fill="#f2f2f2" stroke="#333"/>
    <text x="974" y="228" font-family="Inter" font-size="9" text-anchor="middle" fill="#111">TEAMFS</text>
    </svg>'''

GLASSES = '''<svg width="260" height="70" viewBox="0 0 260 70" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="lens" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2b38"/><stop offset=".6" stop-color="#090910"/><stop offset="1" stop-color="#3a1f4a"/></linearGradient></defs>
<path d="M8 14 Q 60 4 112 14 Q 118 46 86 60 Q 40 66 22 44 Q 10 30 8 14Z" fill="url(#lens)" stroke="#c9a227" stroke-width="4"/>
<path d="M148 14 Q 200 4 252 14 Q 250 30 238 44 Q 220 66 174 60 Q 142 46 148 14Z" fill="url(#lens)" stroke="#c9a227" stroke-width="4"/>
<path d="M112 16 Q 130 8 148 16" stroke="#c9a227" stroke-width="5" fill="none"/>
<path d="M24 20 L 60 16" stroke="#fff" stroke-width="5" opacity=".5" stroke-linecap="round"/>
<path d="M164 20 L 200 16" stroke="#fff" stroke-width="5" opacity=".5" stroke-linecap="round"/>
</svg>'''

def chain(w=230, h=90):
    links = []
    for i in range(23):
        t = i/22
        x = 10 + t*(w-20)
        y = 10 + math.sin(t*math.pi)*(h-30)
        links.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="6" fill="none" stroke="url(#gold)" stroke-width="5" transform="rotate({(t-.5)*-70:.0f} {x:.1f} {y:.1f})"/>')
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
    <defs><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2b0"/><stop offset=".5" stop-color="#d9a520"/><stop offset="1" stop-color="#8a5a00"/></linearGradient></defs>
    {"".join(links)}</svg>'''

BANDANA = '''<svg width="220" height="110" viewBox="0 0 220 110" xmlns="http://www.w3.org/2000/svg">
<defs><pattern id="pz" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="3" fill="#fff" opacity=".8"/><path d="M0 0 L6 6 M22 0 L16 6" stroke="#fff" stroke-width="1.5" opacity=".6"/></pattern></defs>
<path d="M4 14 Q 110 34 216 14 L 196 40 Q 140 70 112 104 Q 82 70 24 40 Z" fill="#c8102e" stroke="#7a0618" stroke-width="3"/>
<path d="M4 14 Q 110 34 216 14 L 196 40 Q 140 70 112 104 Q 82 70 24 40 Z" fill="url(#pz)"/>
</svg>'''

# Posiciones de los perros dentro del auto (coordenadas relativas al auto, ancho 1000)
def dogs_html(car_x, car_y, s=1.0, bob=(0, 0, 0)):
    """Devuelve HTML de los perros + accesorios, con capa detrás de la carrocería."""
    # Ragnar: imagen 390x430 -> ancho 300
    rw = 280*s; rs = rw/355
    rx = car_x + 390*s; ry = car_y + 128*s - 330*s + bob[0]
    # Bella: 450x600 -> ancho 250
    bw = 265*s; bs = bw/450
    bx = car_x + 610*s; by = car_y + 120*s - 335*s + bob[1]
    # Kopito: 820x1100 -> ancho 230
    kw = 195*s; ks = kw/820
    kx = car_x + 790*s; ky = car_y + 118*s - 225*s + bob[2]
    g_w = 128*rs/ (128/ (260*0.5)) if False else 128*rs*1.05
    return f'''
    <img src="{b64('d_bella.png')}" style="position:absolute;left:{bx}px;top:{by}px;width:{bw}px;filter:saturate(1.08) contrast(1.05) drop-shadow(0 0 10px rgba(255,140,80,.55)) sepia(.08)">
    <div style="position:absolute;left:{bx+bw*.27}px;top:{by+bs*300}px;width:{bw*.48}px">{BANDANA.replace('width="220" height="110"', f'width="{bw*.48}" height="{bw*.24}"')}</div>
    <img src="{b64('d_kopito.png')}" style="position:absolute;left:{kx}px;top:{ky}px;width:{kw}px;filter:saturate(1.05) contrast(1.05) drop-shadow(0 0 10px rgba(255,140,80,.55)) sepia(.08)">
    <img src="{b64('d_ragnar.png')}" style="position:absolute;left:{rx}px;top:{ry}px;width:{rw}px;filter:saturate(1.12) contrast(1.08) drop-shadow(0 0 10px rgba(255,140,80,.55)) sepia(.08)">
    <div style="position:absolute;left:{rx+rs*52}px;top:{ry+rs*78}px;width:{rs*200}px">{GLASSES.replace('width="260" height="70"', f'width="{rs*200}" height="{rs*54}"')}</div>
    <div style="position:absolute;left:{rx+rs*40}px;top:{ry+rs*265}px;width:{rs*240}px">{chain(230,90).replace('width="230" height="90"', f'width="{rs*240}" height="{rs*94}"', 1)}</div>
    '''

def page(w, h, body, extra_css=""):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
    html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:transparent}}
    .abs{{position:absolute}} {extra_css}</style></head><body>{body}</body></html>'''

def render(html, out, w, h, transparent=False):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(html)
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(D / out), omit_background=transparent)
        b.close()

def car_layer_html(w, h, car_x, car_y, s=1.0, bob=(0,0,0)):
    return (f'<div class="abs" style="left:{car_x}px;top:{car_y}px;transform:scale({s});transform-origin:0 0">{car_back()}</div>'
            + dogs_html(car_x, car_y, s, bob)
            + f'<div class="abs" style="left:{car_x}px;top:{car_y}px;transform:scale({s});transform-origin:0 0">{car_front()}</div>')

if __name__ == "__main__":
    W, H = 1080, 1350
    html = page(W, H, f'<div class="abs">{background(W, H, 980)}</div>' + car_layer_html(W, H, 40, 830))
    render(html, "test_scene.png", W, H)
    print("ok")
