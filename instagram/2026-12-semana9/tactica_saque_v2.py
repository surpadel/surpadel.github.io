"""Reel 'Táctica Sur n.º 6 v2: Sacá y subí' (1080x1920, 25 s, todo con código, USD 0).

Cambios de Nico (Telegram, 22/12 22:22): simplificar a dos ideas.
  MAL: sacar y quedarte en la zona prohibida (te la juegan a los pies).
  BIEN: sacar y subir a la red.
Fuente: Manu Martín (@manumartin83), Padel Magazine 8/7/2021: evitar la zona de transición,
"corres el riesgo de que te jueguen en los pies".
Reusa tactica_saque.py (v1), que reusa tactica_centro.py (semana 7).
Uso: FONTS_DIR=... LOGO_PNG=... python3 instagram/2026-12-semana9/tactica_saque_v2.py [--solo-tapa] [--cuadros 1,8,13]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tactica_saque as v1
from tactica_saque import base, t, M, CW, CH, aplicar

HOT = t['hot']
BODY = aplicar(v1.BODY, [
    ('font-size=42 fill="{0}">SEGUÍS</text>'.format(HOT), 'font-size=42 fill="{0}">¡GANASTE</text>'.format(HOT)),
    ('font-size=42 fill="{0}">EN LA RED</text>'.format(HOT), 'font-size=42 fill="{0}">LA RED!</text>'.format(HOT)),
    ("Al sacar,<br><span>nunca en<br>el medio</span>", "Sacá<br><span>y subí</span>"),
])

JS = v1.JS
ini = JS.index("const TITLES=[")
fin = JS.index("];", ini) + 2
JS = JS[:ini] + """const TITLES=[
 [0,3.6,'Sacás y te quedás<br><span class=r>en la zona prohibida</span><small>…y te la juegan a los pies</small>'],
 [3.6,11.4,'<div class=num>✗ ASÍ NO</div><br>Sacar y quedarte<br><span class=r>en el medio</span><small>Entre la red y el fondo, la bola te cae a los pies</small>'],
 [11.4,19.2,'<div class=num>✓ ASÍ SÍ</div><br>Sacá<br><span class=g>y subí a la red</span><small>Pasá rápido por el medio y voleá</small>'],
];""" + JS[fin:]

ini = JS.index("  if(T<3.6){")
fin = JS.index("  } else { ours=")
JS = JS[:ini] + """  if(T<3.6){ // gancho: saca, se queda en el medio y le juegan a los pies
    const f=function(s){ if(s<0.3) return null; if(s<1.1) return serve(s,0.3,1.1); return feet(s,1.3,2.3); };
    const b=f(Math.min(T,2.3)); if(b){ bshow=T<2.8?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(Math.max(0.3,T-1.2),Math.min(T,2.3),f))); $('trail').setAttribute('opacity',0.8); }
    const ko=ease(seg(T,0.7,1.8)); ours=[[2.7,12.6],[lerp(7.4,6.4,ko),lerp(19.4,15.2,ko)]];
    $('marg').setAttribute('opacity',0.9*fade(T,1.9,3.6,.3));
    if(T>2.3){ const q=P(6.4,17.9); $('boom').setAttribute('transform','translate('+q[0]+','+q[1]+') scale('+(0.6+0.6*seg(T,2.3,2.6))+')'); $('boom').setAttribute('opacity',fade(T,2.3,3.5,.2)); }
  } else if(T<11.4){ // ASÍ NO: saca, se queda en la zona prohibida, devolución a los pies
    $('marg').setAttribute('opacity',0.9*fade(T,3.8,11.2,.4));
    const f=function(s){ if(s<4.2) return null; if(s<5.0) return serve(s,4.2,5.0); return feet(s,5.4,6.8); };
    const b=f(Math.min(T,6.8)); if(b){ bshow=T<7.4?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(Math.max(4.2,T-1.4),Math.min(T,6.8),f))); $('trail').setAttribute('opacity',0.8); }
    const ko=ease(seg(T,4.6,6.0)); ours=[[2.7,12.6],[lerp(7.4,6.4,ko),lerp(19.4,15.2,ko)]];
    if(T>6.8){ const q=P(6.4,17.9); $('boom').setAttribute('transform','translate('+q[0]+','+q[1]+') scale('+(0.6+0.6*seg(T,6.8,7.1))+')'); $('boom').setAttribute('opacity',fade(T,6.8,10.6,.2)); }
  } else if(T<19.2){ // ASÍ SÍ: saca y sube a la red; devolución y volea
    $('marg').setAttribute('opacity',0.5*fade(T,11.4,14.4,.4));
    const ret=function(s,a,b){ const k=seg(s,a,b); return [lerp(2.7,6.9,k),lerp(2.4,12.0,k),0.5+0.7*4*k*(1-k)]; };
    const vol=function(s,a,b){ const k=seg(s,a,b); return [lerp(6.9,3.6,k),lerp(12.0,4.2,k),lerp(1.0,0.3,k)]; };
    const f=function(s){ if(s<11.7) return null; if(s<12.5) return serve(s,11.7,12.5); if(s<14.1) return ret(s,12.8,14.1); return vol(s,14.2,15.0); };
    const b=f(Math.min(T,15.0)); if(b){ bshow=T<15.6?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(Math.max(11.7,T-1.4),Math.min(T,15.0),f))); $('trail').setAttribute('opacity',0.8); }
    const ko=ease(seg(T,12.0,14.0)); ours=[[2.7,12.6],[lerp(7.4,7.0,ko),lerp(19.4,12.6,ko)]];
    if(T>15.0){ const q=P(5,7.0); $('okb').setAttribute('transform','translate('+q[0]+','+q[1]+') scale('+(0.6+0.6*seg(T,15.0,15.3))+')'); $('okb').setAttribute('opacity',fade(T,15.0,16.8,.2)); }
""" + JS[fin:]
JS = JS.replace("} else { ours=[[2.7,12.6],[7.0,12.4]]; }", "} else { ours=[[2.7,12.6],[7.0,12.6]]; }")

if __name__ == "__main__":
    base.OUT = pathlib.Path(__file__).resolve().parent
    base.NOMBRE = "tactica-sur-6-saque-v2"
    base.HTML, base.BODY, base.JS = v1.HTML, BODY, JS
    base.main()
