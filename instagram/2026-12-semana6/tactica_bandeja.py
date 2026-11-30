"""Reel 'Táctica Sur n.º 4: La bandeja no es para ganar' (1080x1920, ~25 s, todo con código, USD 0).

Una sola idea (Manu Martín, @manumartin83): la bandeja es un golpe de control, para mantener la red,
jugar con margen y obligar al rival a pegar una bola más. Error típico: pegarla fuerte y no volver a la red.
Cita textual: "Es un golpe de control. Un golpe para mantener la red, jugar con margen y obligar al rival a pegar una bola más."
Reusa estilo y armado de instagram/2026-11-semana5/tactica_medio.py y tactica_alto.py.
Uso: FONTS_DIR=... LOGO_PNG=... python3 instagram/2026-12-semana6/tactica_bandeja.py [--fps 30] [--solo-tapa] [--cuadros 1,8,13]
"""
import sys, pathlib
S5 = pathlib.Path(__file__).resolve().parents[1] / "2026-11-semana5"
sys.path.insert(0, str(S5))
import tactica_medio as base
import tactica_alto as alto
from tactica_medio import gen, t, M, CW, CH, R


def aplicar(texto, cambios):
    for a, b in cambios:
        assert texto.count(a) == 1, a
        texto = texto.replace(a, b)
    return texto


FONDO = gen.b64(R / "marca/fondos/fondo-03-cesped-linea.jpg")
HTML = alto.HTML.replace(alto.FONDO, FONDO) + "\n.rule .q{font-family:BC;font-style:italic;font-weight:800;font-size:74px;line-height:1.02;text-transform:uppercase;text-align:center;padding:0 70px}\n.rule .q span{color:" + t['hot'] + "}"

import re
_B = re.sub(r'<rect x=[\d.]+ y=[\d.]+ width=[\d.]+ height=[\d.]+ (fill="[^"]+" opacity=\.22)', lambda m: f'<rect x={0.4*M} y={0.5*M} width={CW-0.8*M} height={3.0*M} ' + m.group(1), alto.BODY)
_B = re.sub(r'<text x=([\d.]+) y=[\d.]+ (text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=40)', lambda m: f'<text x={m.group(1)} y={3.95*M} ' + m.group(2), _B)
BODY = aplicar(_B, [
    ("N.º 3 · Más alto", "N.º 4 · La bandeja"),
    (">MARGEN</text>", ">SIN APURO</text>"),
    (">¡A LA RED!</text>", ">¡CHAU RED!</text>"),
    ('font-size=42 fill="{0}">ERROR</text>'.format(t['hot']), 'font-size=42 fill="{0}">SEGUÍS</text>'.format(t['hot'])),
    ('font-size=42 fill="{0}">DEL RIVAL</text>'.format(t['hot']), 'font-size=42 fill="{0}">EN LA RED</text>'.format(t['hot'])),
    ("Ante la duda<br><span>más alto</span>", "La bandeja<br><span>no es para ganar</span>"),
    ("""<div class=rule id=rule><div class=h>EL DATO</div>
 <div class=st><b>½</b>de los errores</div><div class="st last">va a la red</div>
 <div class=ft>Hombres 51,4% · Mujeres 45,3%<br>en partidos de profesionales</div>
 <div class=src>Ramírez Ortega, Sánchez Pay y Sánchez-Alcaraz (2025)<br>Padel Scientific Journal · 1.068 golpes, WPT Valencia 2021</div></div>""",
     """<div class=rule id=rule><div class=h>LA IDEA</div>
 <div class=q>“Es un golpe <span>de control</span>”</div>
 <div class=ft>Para mantener la red, jugar con margen<br>y obligar al rival a pegar una bola más</div>
 <div class=src>Manu Martín, entrenador · @manumartin83</div></div>"""),
])

JS = """
const M=%(M)d, CW=%(CW)d, CH=%(CH)d, HOT='%(HOT)s', ACC='%(ACC)s';
const $=id=>document.getElementById(id);
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const seg=(t,a,b)=>clamp((t-a)/(b-a),0,1);
const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
const lerp=(a,b,k)=>a+(b-a)*k;
const fade=(t,a,b,f=.35)=>Math.min(seg(t,a,a+f),1-seg(t,b-f,b));
function P(x,y){return [x*M,y*M];}
const TITLES=[
 [0,3.6,'Querés ganar el punto<br><span class=r>con la bandeja</span><small>…y perdés la red</small>'],
 [3.6,11.4,'<div class=num>1 · CONTROL</div><br>No la revientes:<br><span class=g>jugala con margen</span><small>Que pase y llegue sin apuro</small>'],
 [11.4,19.2,'<div class=num>2 · VOLVÉ A LA RED</div><br>Pegás y<br><span class=g>volvés adelante</span><small>Que el rival tenga que pegar una bola más</small>'],
];
let lastTitle=-1;
function circ(px,py,r,fill,stroke){ return '<circle cx='+px+' cy='+py+' r='+r+' fill="'+fill+'" stroke="'+stroke+'" stroke-width=6 />'; }
function players(ours,rivals){
  let s='';
  for(const [x,y] of ours){const [px,py]=P(x,y); s+=circ(px,py,30,HOT,'#071528');}
  for(const [x,y] of rivals){const [px,py]=P(x,y); s+=circ(px,py,30,'#ff4d4d','#2a0b0b');}
  $('players').innerHTML=s;
}
function ballAt(x,y,z,show){
  const [px,py]=P(x,y);
  $('shadow').setAttribute('cx',px); $('shadow').setAttribute('cy',py); $('shadow').setAttribute('opacity',show);
  $('ball').setAttribute('cx',px); $('ball').setAttribute('cy',py-z*M*0.8); $('ball').setAttribute('r',15+z*2.2); $('ball').setAttribute('opacity',show);
}
function pathOf(pts){ let d=''; pts.forEach(function(p,i){ d+=(i?'L':'M')+p[0]+' '+p[1]; }); return d; }
function pts(t0,t1,f){ const r=[]; for(let s=t0;s<=t1;s+=0.04){const b=f(s); if(b){const q=P(b[0],b[1]); r.push([q[0],q[1]-b[2]*M*0.8]);}} return r; }
// globo del rival: de (3,4.5) a (7,14.6)
function lob(s,a,b){ const k=seg(s,a,b); return [lerp(3,7,k),lerp(4.5,14.6,k),0.8+3.2*4*k*(1-k)+1.4*k]; }
// bandeja fuerte: de (7,14.6) al fondo (4,0.6), rebota y vuelve a (4.6,4)
function hard(s,a,b){ const k=seg(s,a,b); if(k<0.6){const q=k/0.6; return [lerp(7,4,q),lerp(14.6,0.6,q),lerp(2.2,0.6,q)];} const q=(k-0.6)/0.4; return [lerp(4,4.6,q),lerp(0.6,4,q),0.6+0.6*q]; }
// contra del rival: de (4.6,4) a (8.4,18.6), rápida
function counter(s,a,b){ const k=seg(s,a,b); return [lerp(4.6,8.4,k),lerp(4,18.6,k),lerp(1.2,0.3,k)]; }
// bandeja con control: de (7,14.6) a (5,2.2), arco suave
function soft(s,a,b){ const k=seg(s,a,b); return [lerp(7,5,k),lerp(14.6,2.2,k),2.2-1.8*k+0.9*4*k*(1-k)]; }
// defensa del rival: de (5,2.2) a (6.4,11.6)
function def(s,a,b){ const k=seg(s,a,b); return [lerp(5,6.4,k),lerp(2.2,11.6,k),0.6+1.6*4*k*(1-k)]; }
window.render=function(T){
  $('bg').style.transform='scale('+(1+T*0.004)+')';
  let ti=-1; for(let i=0;i<TITLES.length;i++) if(T>=TITLES[i][0]&&T<TITLES[i][1]) ti=i;
  if(ti!==lastTitle){ $('tt').innerHTML= ti>=0?TITLES[ti][2]:''; lastTitle=ti; }
  if(ti>=0){ const a=TITLES[ti][0], b=TITLES[ti][1]; $('tt').style.opacity=fade(T,a,b,.3); $('tt').style.transform='translateY('+((1-seg(T,a,a+.35))*30)+'px)'; }
  else $('tt').style.opacity=0;
  let ours=[[3,12],[7,14.6]], riv=[[3,4.5],[7,5]], bshow=0;
  ['boom','okb','marg','ghost','trail'].forEach(function(i){ $(i).setAttribute('opacity',0); });
  if(T<3.6){ // gancho: bandeja fuerte, vuelve del fondo, contra y perdimos la red
    const f=function(s){ if(s<0.3) return null; if(s<1.5) return hard(s,0.3,1.5); return counter(s,1.6,2.3); };
    const b=f(Math.min(T,2.3)); if(b){ bshow=T<2.8?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(Math.max(0.3,T-1.4),Math.min(T,2.3),f))); $('trail').setAttribute('opacity',0.8); }
    const kr=ease(seg(T,1.0,1.5)); riv=[[lerp(3,4.6,kr),lerp(4.5,4.4,kr)],[7,5]];
    const ko=ease(seg(T,1.6,2.3)); ours=[[3,12],[7,lerp(14.6,15.4,ko)]];
    if(T>2.3){ const q=P(5,16.2); $('boom').setAttribute('transform','translate('+q[0]+','+q[1]+') scale('+(0.6+0.6*seg(T,2.3,2.6))+')'); $('boom').setAttribute('opacity',fade(T,2.3,3.5,.2)); }
  } else if(T<11.4){ // control: el fuerte fantasma vs la bandeja con margen
    $('ghost').setAttribute('d',pathOf(pts(0.3,1.5,function(s){return hard(s,0.3,1.5);}))); $('ghost').setAttribute('opacity',0.95*fade(T,3.8,11.2,.4));
    const kp=ease(seg(T,4.0,5.4)); ours=[[3,12],[7,lerp(12,14.6,kp)]];
    const f=function(s){ if(s<4.0) return null; if(s<5.6) return lob(s,4.0,5.6); if(s<6.0) return [7,14.6,2.2]; return soft(s,6.0,8.4); };
    const b=f(Math.min(T,8.4)); if(b){ bshow=1; ballAt(b[0],b[1],b[2],1); $('trail').setAttribute('d',pathOf(pts(Math.max(4.0,T-2.4),Math.min(T,8.4),f))); $('trail').setAttribute('opacity',0.8); }
    $('marg').setAttribute('opacity',seg(T,7.8,8.4)*(1-seg(T,10.8,11.3)));
    const kr=ease(seg(T,7.0,8.4)); riv=[[3,4.5],[lerp(7,5.4,kr),lerp(5,2.6,kr)]];
  } else if(T<19.2){ // volvé a la red: el que pegó vuelve; el rival defiende y nosotros seguimos arriba
    const kp=ease(seg(T,11.8,13.4)); ours=[[3,12],[7,lerp(14.6,12,kp)]];
    riv=[[3,4.5],[5.4,2.6]];
    const f=function(s){ return s<13.6?null:def(s,13.6,15.2); };
    const b=f(Math.min(T,15.2)); if(b){ bshow=T<16.4?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(13.6,Math.min(T,15.2),f))); $('trail').setAttribute('opacity',0.8); }
    if(T>15.2){ const q=P(5,9); $('okb').setAttribute('transform','translate('+q[0]+','+q[1]+') scale('+(0.6+0.6*seg(T,15.2,15.5))+')'); $('okb').setAttribute('opacity',fade(T,15.2,16.8,.2)); }
  } else { ours=[[3,12],[7,12]]; riv=[[3,4.5],[5.4,2.6]]; }
  if(!bshow){ $('ball').setAttribute('opacity',0); $('shadow').setAttribute('opacity',0); }
  players(ours,riv);
  $('won').style.opacity=fade(T,16.6,19.3,.3); $('won').style.transform='scale('+(0.85+0.15*ease(seg(T,16.6,17.0)))+')';
  const st=fade(T,19.2,22.2,.35); $('rule').style.opacity=st; $('rule').style.transform='scale('+(0.94+0.06*seg(T,19.2,19.7))+')';
  const c=seg(T,22.0,22.5); $('close').style.opacity=c; $('brand').style.opacity=1-c;
  $('court').style.opacity=1-c*0.7;
};
""" % dict(M=M, CW=CW, CH=CH, HOT=t['hot'], ACC=t['acc'])


if __name__ == "__main__":
    base.OUT = pathlib.Path(__file__).resolve().parent
    base.NOMBRE = "tactica-sur-4-bandeja"
    base.HTML, base.BODY, base.JS = HTML, BODY, JS
    base.main()
