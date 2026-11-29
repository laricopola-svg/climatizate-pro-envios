import sys
from scene import *
from hud import *

W, H = 1080, 1350
CX, CY = 40, 830
bg = f'<div class="abs">{background(W, H, 980)}</div>'
car = car_layer_html(W, H, CX, CY)
grade = '<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(120,40,160,.18),rgba(255,120,60,.16) 60%,rgba(0,0,0,0));mix-blend-mode:soft-light"></div>'
vignette = '<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 55%,transparent 55%,rgba(0,0,0,.55))"></div>'
tags = (tag(CX+530, 500, "RAGNAR", "EL JEFE") + tag(CX+745, 485, "BELLA", "LA MODELO", "#ff7ad9")
        + tag(CX+890, 590, "KOPITO", "LA NOVATA", "#7fd6ff", .9))
sub = subtitle('<span style="color:#ffd23f">RAGNAR:</span> Súbanse, que el asado de fin de año no se come solo.', bottom=60, size=34, left=215)
html = page(W, H, bg + car + grade + vignette + title(205, 158) + top_hud() + tags
            + minimap(30, 34, 160) + sub)
render(html, "slide_01.png", W, H)
print("ok")
