"""Reel 'Táctica Sur n.º 5: Si dudás, jugá al centro' (1080x1920, ~25 s, todo con código, USD 0).

Una sola idea (Win Set Method, @winsetmethod): "Todo empieza con una buena volea al centro
que obliga a los rivales a defender". El centro genera duda entre los rivales y les quita ángulo.
Gancho: volea al ángulo -> el rival llega y te pasa. 1: volea al medio, los dos dudan.
2: desde el medio no tienen ángulo, la bola vuelve a tu zona y seguís en la red.
Reusa tactica_bandeja.py (semana 6), que a su vez reusa tactica_alto.py / tactica_medio.py (semana 5).
Uso: FONTS_DIR=... python3 instagram/2026-12-semana7/tactica_centro.py [--fps 30] [--solo-tapa] [--cuadros 1,8,13]
"""
import sys, pathlib, re
S6 = pathlib.Path(__file__).resolve().parents[1] / "2026-12-semana6"
sys.path.insert(0, str(S6))
import tactica_bandeja as bj
from tactica_bandeja import base, aplicar, gen, t, M, CW, CH, R

FONDO = gen.b64(R / "marca/fondos/fondo-05-focos.jpg")
HTML = bj.HTML.replace(bj.FONDO, FONDO)

_B = re.sub(r'<rect x=[\d.]+ y=[\d.]+ width=([\d.]+) height=[\d.]+ (fill="[^"]+" opacity=\.22)',
            lambda m: f'<rect x={2.6*M} y={3.4*M} width={CW-5.2*M} height={2.4*M} rx=24 ' + m.group(2), bj.BODY)
_B = re.sub(r'<text x=([\d.]+) y=[\d.]+ (text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=40)',
            lambda m: f'<text x={m.group(1)} y={7.0*M} ' + m.group(2), _B)
BODY = aplicar(_B, [
    ("N.º 4 · La bandeja", "N.º 5 · Al centro"),
    (">SIN APURO</text>", ">¿TUYA? ¿MÍA?</text>"),
    (">¡CHAU RED!</text>", ">¡PASANTE!</text>"),
    ('font-size=42 fill="{0}">SEGUÍS</text>'.format(t['hot']), 'font-size=42 fill="{0}">VUELVE</text>'.format(t['hot'])),
    ('font-size=42 fill="{0}">EN LA RED</text>'.format(t['hot']), 'font-size=42 fill="{0}">A TU ZONA</text>'.format(t['hot'])),
    ("La bandeja<br><span>no es para ganar</span>", "Si dudás,<br><span>jugá al centro</span>"),
    ("“Es un golpe <span>de control</span>”", "“Una buena volea <span>al centro</span>”"),
    ("Para mantener la red, jugar con margen<br>y obligar al rival a pegar una bola más", "obliga a los rivales a defender"),
    ("Manu Martín, entrenador · @manumartin83", "Win Set Method · @winsetmethod"),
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
 [0,3.6,'Buscás el ángulo<br><span class=r>y te pasan</span><small>…el rival llegó y abrió más</small>'],
 [3.6,11.4,'<div class=num>1 · AL MEDIO</div><br>Volea entre<br><span class=g>los dos rivales</span><small>Dudan: ¿quién la juega?</small>'],
 [11.4,19.2,'<div class=num>2 · SIN ÁNGULO</div><br>Desde el medio<br><span class=g>no te abren la cancha</span><small>Defienden y seguís en la red</small>'],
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
// volea al ángulo: de (6.6,12.2) a (9.4,5.6)
function wide(s,a,b){ const k=seg(s,a,b); return [lerp(6.6,9.4,k),lerp(12.2,5.6,k),lerp(1.0,0.3,k)]; }
// pasante del rival: de (9.4,5.6) por la paralela a (9.5,18.6)
function pass(s,a,b){ const k=seg(s,a,b); return [lerp(9.4,9.5,k),lerp(5.6,18.6,k),lerp(0.4,0.3,k)+0.6*4*k*(1-k)]; }
// globo de entrada del rival al centro de nuestra cancha
function feed(s,a,b){ const k=seg(s,a,b); return [lerp(3,6.6,k),lerp(4.5,12.2,k),0.6+1.4*4*k*(1-k)]; }
// volea al centro: de (6.6,12.2) a (5,4.4)
function mid(s,a,b){ const k=seg(s,a,b); return [lerp(6.6,5,k),lerp(12.2,4.4,k),lerp(1.0,0.3,k)]; }
// defensa del rival desde el centro: de (5,4.2) a (5.3,12.4), sin ángulo
function def(s,a,b){ const k=seg(s,a,b); return [lerp(5,5.3,k),lerp(4.2,12.4,k),0.5+1.5*4*k*(1-k)]; }
window.render=function(T){
  $('bg').style.transform='scale('+(1+T*0.004)+')';
  let ti=-1; for(let i=0;i<TITLES.length;i++) if(T>=TITLES[i][0]&&T<TITLES[i][1]) ti=i;
  if(ti!==lastTitle){ $('tt').innerHTML= ti>=0?TITLES[ti][2]:''; lastTitle=ti; }
  if(ti>=0){ const a=TITLES[ti][0], b=TITLES[ti][1]; $('tt').style.opacity=fade(T,a,b,.3); $('tt').style.transform='translateY('+((1-seg(T,a,a+.35))*30)+'px)'; }
  else $('tt').style.opacity=0;
  let ours=[[3.4,12.2],[6.6,12.2]], riv=[[3,4.5],[7,5]], bshow=0;
  ['boom','okb','marg','ghost','trail'].forEach(function(i){ $(i).setAttribute('opacity',0); });
  if(T<3.6){ // gancho: volea al ángulo, el rival llega y pasa por la paralela
    const f=function(s){ if(s<0.3) return null; if(s<1.1) return wide(s,0.3,1.1); return pass(s,1.2,2.2); };
    const b=f(Math.min(T,2.2)); if(b){ bshow=T<2.7?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(Math.max(0.3,T-1.4),Math.min(T,2.2),f))); $('trail').setAttribute('opacity',0.8); }
    const kr=ease(seg(T,0.4,1.1)); riv=[[3,4.5],[lerp(7,9.2,kr),lerp(5,5.2,kr)]];
    const ko=ease(seg(T,1.3,2.2)); ours=[[3.4,12.2],[lerp(6.6,8.2,ko),lerp(12.2,13,ko)]];
    if(T>2.2){ const q=P(7.4,16.4); $('boom').setAttribute('transform','translate('+q[0]+','+q[1]+') scale('+(0.6+0.6*seg(T,2.2,2.5))+')'); $('boom').setAttribute('opacity',fade(T,2.2,3.5,.2)); }
  } else if(T<11.4){ // al medio: el ángulo como fantasma, la volea al centro y los dos dudan
    $('ghost').setAttribute('d',pathOf(pts(0.3,1.1,function(s){return wide(s,0.3,1.1);}))); $('ghost').setAttribute('opacity',0.95*fade(T,3.8,11.2,.4));
    const f=function(s){ if(s<4.0) return null; if(s<5.6) return feed(s,4.0,5.6); if(s<5.9) return [6.6,12.2,1.0]; return mid(s,5.9,7.0); };
    const b=f(Math.min(T,7.0)); if(b){ bshow=1; ballAt(b[0],b[1],b[2],1); $('trail').setAttribute('d',pathOf(pts(Math.max(5.9,T-1.4),Math.min(T,7.0),f))); $('trail').setAttribute('opacity',0.8); }
    const kr=ease(seg(T,6.0,7.2)); riv=[[lerp(3,4.2,kr),lerp(4.5,4.3,kr)],[lerp(7,5.8,kr),lerp(5,4.4,kr)]];
    $('marg').setAttribute('opacity',seg(T,7.0,7.5)*(1-seg(T,10.8,11.3)));
  } else if(T<19.2){ // sin ángulo: defienden desde el medio, la bola vuelve a nuestra zona
    riv=[[4.2,4.3],[5.8,4.4]];
    const kr=ease(seg(T,11.6,12.4)); riv=[[lerp(4.2,3.2,kr),lerp(4.3,3.6,kr)],[lerp(5.8,5.2,kr),lerp(4.4,4.0,kr)]];
    const f=function(s){ return s<12.8?null:def(s,12.8,14.6); };
    const b=f(Math.min(T,14.6)); if(b){ bshow=T<16.2?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(12.8,Math.min(T,14.6),f))); $('trail').setAttribute('opacity',0.8); }
    const ko=ease(seg(T,13.2,14.4)); ours=[[3.4,12.2],[lerp(6.6,5.6,ko),12.2]];
    if(T>14.6){ const q=P(5,9); $('okb').setAttribute('transform','translate('+q[0]+','+q[1]+') scale('+(0.6+0.6*seg(T,14.6,14.9))+')'); $('okb').setAttribute('opacity',fade(T,14.6,16.6,.2)); }
  } else { ours=[[3.4,12.2],[5.6,12.2]]; riv=[[3.2,3.6],[5.2,4.0]]; }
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
    base.NOMBRE = "tactica-sur-5-centro"
    base.HTML, base.BODY, base.JS = HTML, BODY, JS
    base.main()
