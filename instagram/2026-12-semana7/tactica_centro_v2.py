"""Táctica Sur n.º 5 v2: 'Si dudás, al centro y profunda' (cambios pedidos por Nico el 11/12).

- Sin la palabra "pasante": el gancho cierra con "¡TE PASARON!".
- La volea al medio va PROFUNDA: pica cerca del fondo, entre los dos rivales, que defienden desde atrás.
Reusa tactica_centro.py (v1) y solo cambia textos y trayectorias.
Uso: FONTS_DIR=... python3 instagram/2026-12-semana7/tactica_centro_v2.py [--fps 30] [--solo-tapa] [--cuadros 1,8,13]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tactica_centro as v1
from tactica_centro import base, M

def rep(s, a, b):
    assert a in s, a
    return s.replace(a, b)

BODY = v1.BODY
BODY = rep(BODY, '<text id=boomt y=16 text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=46 fill="#ff4d4d">¡PASANTE!</text>',
            '<text y=-6 text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=46 fill="#ff4d4d">¡TE</text><text y=40 text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=46 fill="#ff4d4d">PASARON!</text>')
BODY = rep(BODY, f"y={3.4*M} width=", f"y={0.4*M} width=")
BODY = rep(BODY, f"height={2.4*M} rx=24", f"height={2.8*M} rx=24")
BODY = rep(BODY, f"<text x=", "<text x=", )
import re
BODY = re.sub(r'y=%s (text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=40)' % re.escape(str(7.0*M)),
              lambda m: f'y={4.6*M} ' + m.group(1), BODY)
BODY = rep(BODY, "Si dudás,<br><span>jugá al centro</span>", "Si dudás,<br><span>al centro y profunda</span>")

JS = v1.JS
for a, b in [
    ("'<div class=num>1 · AL MEDIO</div><br>Volea entre<br><span class=g>los dos rivales</span><small>Dudan: ¿quién la juega?</small>'",
     "'<div class=num>1 · AL CENTRO Y PROFUNDA</div><br>Volea al medio<br><span class=g>y bien al fondo</span><small>Dudan y tienen que defender desde atrás</small>'"),
    ("'<div class=num>2 · SIN ÁNGULO</div><br>Desde el medio<br><span class=g>no te abren la cancha</span><small>Defienden y seguís en la red</small>'",
     "'<div class=num>2 · SIN ÁNGULO</div><br>Desde el fondo<br><span class=g>no te abren la cancha</span><small>Defienden alto y seguís en la red</small>'"),
    # volea al centro y profunda: pica cerca del fondo rival
    ("function mid(s,a,b){ const k=seg(s,a,b); return [lerp(6.6,5,k),lerp(12.2,4.4,k),lerp(1.0,0.3,k)]; }",
     "function mid(s,a,b){ const k=seg(s,a,b); return [lerp(6.6,5,k),lerp(12.2,1.6,k),lerp(1.0,0.2,k)+0.5*4*k*(1-k)]; }"),
    # defensa desde el fondo, sin ángulo
    ("function def(s,a,b){ const k=seg(s,a,b); return [lerp(5,5.3,k),lerp(4.2,12.4,k),0.5+1.5*4*k*(1-k)]; }",
     "function def(s,a,b){ const k=seg(s,a,b); return [lerp(5,5.3,k),lerp(1.2,12.4,k),0.5+1.8*4*k*(1-k)]; }"),
    # los rivales retroceden y se juntan al medio
    ("riv=[[lerp(3,4.2,kr),lerp(4.5,4.3,kr)],[lerp(7,5.8,kr),lerp(5,4.4,kr)]];",
     "riv=[[lerp(3,4.1,kr),lerp(4.5,1.3,kr)],[lerp(7,5.9,kr),lerp(5,1.4,kr)]];"),
    ("const q=P(7.4,16.4);", "const q=P(6.3,16.2);"),
    ("riv=[[4.2,4.3],[5.8,4.4]];", "riv=[[4.1,1.3],[5.9,1.4]];"),
    ("riv=[[lerp(4.2,3.2,kr),lerp(4.3,3.6,kr)],[lerp(5.8,5.2,kr),lerp(4.4,4.0,kr)]];",
     "riv=[[lerp(4.1,3.4,kr),lerp(1.3,1.0,kr)],[lerp(5.9,5.1,kr),lerp(1.4,1.1,kr)]];"),
    ("riv=[[3.2,3.6],[5.2,4.0]];", "riv=[[3.4,1.0],[5.1,1.1]];"),
]:
    JS = rep(JS, a, b)

if __name__ == "__main__":
    base.OUT = pathlib.Path(__file__).resolve().parent
    base.NOMBRE = "tactica-sur-5-centro-v2"
    base.HTML, base.BODY, base.JS = v1.HTML, BODY, JS
    base.main()
