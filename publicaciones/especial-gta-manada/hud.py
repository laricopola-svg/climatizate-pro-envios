"""Interfaz estilo videojuego (original, sin marcas de terceros)."""
import math

PAW = '''<svg viewBox="0 0 40 40" width="{s}" height="{s}"><g fill="{c}" stroke="#000" stroke-width="2.5">
<ellipse cx="20" cy="27" rx="10" ry="8.5"/><ellipse cx="9" cy="15" rx="4.5" ry="6"/><ellipse cx="16.5" cy="9" rx="4.5" ry="6"/>
<ellipse cx="24" cy="9" rx="4.5" ry="6"/><ellipse cx="31" cy="15" rx="4.5" ry="6"/></g></svg>'''

def paws(n=5, lit=5, s=46):
    return "".join(PAW.format(s=s, c="#ffffff" if i < lit else "#55555588") for i in range(n))

STROKE = "-webkit-text-stroke:{w}px #000;paint-order:stroke fill;"

def title(top, size=200, sub="MODO HISTORIA · LA MANADA"):
    return f'''
    <div class="abs" style="left:0;right:0;top:{top}px;text-align:center;transform:rotate(-3deg)">
      <div style="font-family:Inter;font-size:{size*.13}px;letter-spacing:{size*.03}px;color:#fff;{STROKE.format(w=size*.03)}text-shadow:0 4px 0 #000">TEAMFS KENNEL CLUB PRESENTA</div>
      <div style="font-family:Anton;font-size:{size}px;line-height:.95;color:#fff;{STROKE.format(w=size*.08)}
           text-shadow:0 {size*.04}px 0 #000, 0 0 {size*.25}px rgba(255,80,140,.6)">BULLY CITY</div>
      <div style="display:inline-block;margin-top:{size*.06}px;background:#000;padding:{size*.03}px {size*.12}px;
           font-family:Bangers;font-size:{size*.24}px;letter-spacing:{size*.015}px;color:#ffd23f">{sub}</div>
    </div>'''

def top_hud(right=36, top=34, clock="20:30", kg="60 KG", lit=5, s=1.0):
    return f'''
    <div class="abs" style="right:{right}px;top:{top}px;text-align:right">
      <div style="font-family:Anton;font-size:{54*s}px;color:#fff;{STROKE.format(w=8*s)}line-height:1">{clock}</div>
      <div style="font-family:Anton;font-size:{64*s}px;color:#7ee36b;{STROKE.format(w=9*s)}line-height:1.05">{kg}</div>
      <div style="margin-top:{6*s}px">{paws(5, lit, int(44*s))}</div>
    </div>'''

def minimap(left=34, bottom=34, d=210, rot=0):
    r = d/2
    roads = []
    for i, (x1, y1, x2, y2, wdt) in enumerate([(-20, 120, 260, 60, 14), (60, -20, 120, 260, 10), (150, -20, 200, 260, 8), (-20, 200, 260, 170, 8)]):
        roads.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#d9d4c7" stroke-width="{wdt}"/>')
    route = '<polyline points="105,105 110,70 190,52 230,40" fill="none" stroke="#ff4fd8" stroke-width="7" stroke-linecap="round"/>'
    return f'''
    <div class="abs" style="left:{left}px;bottom:{bottom}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;
         border:6px solid #000;box-shadow:0 0 0 3px #fff8,0 8px 20px #0008;background:#5a8f5a">
      <svg width="{d}" height="{d}" viewBox="0 0 210 210" style="transform:rotate({rot}deg)">
        <rect width="210" height="210" fill="#6c9a5f"/>
        <rect x="0" y="0" width="210" height="80" fill="#7aa7c9" opacity=".55"/>
        {"".join(roads)}{route}
        <circle cx="190" cy="52" r="10" fill="#ffd23f" stroke="#000" stroke-width="3"/>
        <text x="190" y="57" font-family="Anton" font-size="13" text-anchor="middle">$</text>
      </svg>
      <svg class="abs" style="left:{r-16}px;top:{r-18}px" width="32" height="36" viewBox="0 0 32 36">
        <polygon points="16,2 30,34 16,26 2,34" fill="#fff" stroke="#000" stroke-width="3"/></svg>
    </div>'''

def subtitle(text_html, bottom=60, size=40, left=60):
    return f'''
    <div class="abs" style="left:{left}px;right:50px;bottom:{bottom}px;text-align:center;font-family:Pop;font-size:{size}px;
         line-height:1.25;color:#fff;{STROKE.format(w=7)}">{text_html}</div>'''

def mission_box(text, top=300, left=36, w=520, size=30):
    return f'''
    <div class="abs" style="left:{left}px;top:{top}px;width:{w}px;background:rgba(0,0,0,.72);border-left:8px solid #ffd23f;
         padding:18px 22px;font-family:Pop;font-size:{size}px;line-height:1.25;color:#fff">{text}</div>'''

def tag(x, y, name, role, color="#ffd23f", size=1.0):
    return f'''
    <div class="abs" style="left:{x}px;top:{y}px;transform:translateX(-50%);text-align:center">
      <div style="font-family:Anton;font-size:{40*size}px;color:{color};{STROKE.format(w=7*size)}line-height:1">{name}</div>
      <div style="font-family:Bangers;font-size:{26*size}px;letter-spacing:1px;color:#fff;{STROKE.format(w=5*size)}">{role}</div>
      <div style="width:4px;height:{26*size}px;background:#fff;margin:2px auto 0;box-shadow:0 0 0 2px #000"></div>
    </div>'''

def big_banner(text, color="#ffd23f", top=560, size=150, sub=None):
    s = f'''<div class="abs" style="left:0;right:0;top:{top}px;text-align:center">
      <div style="font-family:Anton;font-size:{size}px;color:{color};{STROKE.format(w=size*.08)}text-shadow:0 {size*.05}px 0 #000;line-height:1">{text}</div>'''
    if sub:
        s += f'<div style="font-family:Pop;font-size:{size*.27}px;color:#fff;{STROKE.format(w=6)}margin-top:10px">{sub}</div>'
    return s + '</div>'
