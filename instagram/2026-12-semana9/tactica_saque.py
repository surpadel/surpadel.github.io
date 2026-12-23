"""Reel 'Táctica Sur n.º 6: Al sacar, nunca en el medio' (1080x1920, 25 s, todo con código, USD 0).

Una sola idea (Manu Martín, @manumartin83, en Padel Magazine 8/7/2021, "¿Qué posiciones adoptar?"):
la zona de transición o "prohibida" (entre la zona de ataque y la de defensa) hay que evitarla
cuando empezás, porque "corres el riesgo de que te jueguen en los pies". Al sacar: el compañero
en la red a la altura del segundo poste, en el medio de su cuadro; el que saca sube un poco detrás
de él, por si viene el globo cruzado, lo juega (bandeja) y vuelve a la red.
Gancho: sacás y te quedás en el medio -> te la juegan a los pies.
Reusa tactica_centro.py (semana 7) -> tactica_bandeja.py -> tactica_alto.py / tactica_medio.py.
Uso: FONTS_DIR=... LOGO_PNG=... python3 instagram/2026-12-semana9/tactica_saque.py [--fps 30] [--solo-tapa] [--cuadros 1,8,13]
"""
import sys, pathlib, re
S7 = pathlib.Path(__file__).resolve().parents[1] / "2026-12-semana7"
sys.path.insert(0, str(S7))
import tactica_centro as v1
from tactica_centro import base, gen, t, M, CW, CH, R, aplicar

FONDO = gen.b64(R / "marca/fondos/fondo-02-red-arena.jpg")
HTML = v1.HTML.replace(v1.FONDO, FONDO)

HOT = t['hot']
# zona prohibida: franja de nuestra cancha entre ataque (red) y defensa (fondo)
MARG = (f'<g id=marg opacity=0><rect x={0.15*M} y={13.6*M} width={CW-0.3*M} height={3.4*M} rx=18 fill="#ff4d4d" opacity=.22 />'
        f'<text x={CW/2} y={15.55*M} text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=40 fill="#ff8080" '
        f'style="paint-order:stroke" stroke="#071528" stroke-width=7>ZONA PROHIBIDA</text></g>')
BODY = re.sub(r'<g id=marg opacity=0>.*?</g>', MARG, v1.BODY, count=1, flags=re.S)
BODY = aplicar(BODY, [
    ("N.º 5 · Al centro", "N.º 6 · Al sacar"),
    ('<text id=boomt y=16 text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=46 fill="#ff4d4d">¡PASANTE!</text>',
     '<text y=-6 text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=46 fill="#ff4d4d">¡A LOS</text>'
     '<text y=40 text-anchor=middle font-family=BC font-style=italic font-weight=800 font-size=46 fill="#ff4d4d">PIES!</text>'),
    ('font-size=42 fill="{0}">VUELVE</text>'.format(HOT), 'font-size=42 fill="{0}">SEGUÍS</text>'.format(HOT)),
    ('font-size=42 fill="{0}">A TU ZONA</text>'.format(HOT), 'font-size=42 fill="{0}">EN LA RED</text>'.format(HOT)),
    ("Si dudás,<br><span>jugá al centro</span>", "Al sacar,<br><span>nunca en<br>el medio</span>"),
    ("“Una buena volea <span>al centro</span>”", "Evitá la <span>zona prohibida</span>"),
    ("obliga a los rivales a defender", "“Corres el riesgo de que<br>te jueguen en los pies”"),
    ("Win Set Method · @winsetmethod", "Manu Martín, entrenador · @manumartin83"),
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
 [0,3.6,'Sacás y te quedás<br><span class=r>en el medio</span><small>…y te la juegan a los pies</small>'],
 [3.6,11.4,'<div class=num>1 · TU COMPAÑERO</div><br>En la red,<br><span class=g>en el 2.º poste</span><small>En el medio de su cuadro, listo para volear</small>'],
 [11.4,19.2,'<div class=num>2 · VOS, UN PASO ATRÁS</div><br>Subí detrás<br><span class=g>de tu compañero</span><small>Si viene el globo cruzado, lo jugás</small>'],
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
// saque cruzado: de nuestro fondo derecho (7.4,19.4) al cuadro del restador (2.7,2.4)
function serve(s,a,b){ const k=seg(s,a,b); return [lerp(7.4,2.7,k),lerp(19.4,2.4,k),0.9+0.4*4*k*(1-k)]; }
// devolución baja a los pies del que se quedó en el medio (6.4,15.2)
function feet(s,a,b){ const k=seg(s,a,b); return [lerp(2.7,6.4,k),lerp(2.4,15.0,k),lerp(0.5,0.05,k)+0.4*4*k*(1-k)]; }
// devolución al compañero en la red (2.7,12.6) y su volea
function toNet(s,a,b){ const k=seg(s,a,b); return [lerp(2.7,2.9,k),lerp(2.4,12.2,k),0.5+0.6*4*k*(1-k)]; }
function volley(s,a,b){ const k=seg(s,a,b); return [lerp(2.9,6.2,k),lerp(12.2,4.2,k),lerp(0.9,0.3,k)]; }
// globo cruzado del restador hacia el que sacó (7.0,13.4) y su bandeja
function lob(s,a,b){ const k=seg(s,a,b); return [lerp(2.7,7.0,k),lerp(2.4,13.4,k),0.6+3.4*4*k*(1-k)]; }
function band(s,a,b){ const k=seg(s,a,b); return [lerp(7.0,3.4,k),lerp(13.2,3.2,k),lerp(1.6,0.3,k)]; }
const RIV=[[2.7,1.6],[7.3,6.4]];
window.render=function(T){
  $('bg').style.transform='scale('+(1+T*0.004)+')';
  let ti=-1; for(let i=0;i<TITLES.length;i++) if(T>=TITLES[i][0]&&T<TITLES[i][1]) ti=i;
  if(ti!==lastTitle){ $('tt').innerHTML= ti>=0?TITLES[ti][2]:''; lastTitle=ti; }
  if(ti>=0){ const a=TITLES[ti][0], b=TITLES[ti][1]; $('tt').style.opacity=fade(T,a,b,.3); $('tt').style.transform='translateY('+((1-seg(T,a,a+.35))*30)+'px)'; }
  else $('tt').style.opacity=0;
  let ours=[[2.7,12.6],[7.4,19.4]], riv=RIV, bshow=0;
  ['boom','okb','marg','ghost','trail'].forEach(function(i){ $(i).setAttribute('opacity',0); });
  if(T<3.6){ // gancho: saca, se queda en el medio y le juegan a los pies
    const f=function(s){ if(s<0.3) return null; if(s<1.1) return serve(s,0.3,1.1); return feet(s,1.3,2.3); };
    const b=f(Math.min(T,2.3)); if(b){ bshow=T<2.8?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(Math.max(0.3,T-1.2),Math.min(T,2.3),f))); $('trail').setAttribute('opacity',0.8); }
    const ko=ease(seg(T,0.7,1.8)); ours=[[2.7,12.6],[lerp(7.4,6.4,ko),lerp(19.4,15.2,ko)]];
    $('marg').setAttribute('opacity',0.9*fade(T,1.9,3.6,.3));
    if(T>2.3){ const q=P(6.4,17.9); $('boom').setAttribute('transform','translate('+q[0]+','+q[1]+') scale('+(0.6+0.6*seg(T,2.3,2.6))+')'); $('boom').setAttribute('opacity',fade(T,2.3,3.5,.2)); }
  } else if(T<11.4){ // el compañero: en la red, a la altura del segundo poste, en el medio de su cuadro
    $('marg').setAttribute('opacity',0.9*fade(T,3.8,11.2,.4));
    const f=function(s){ if(s<4.2) return null; if(s<5.0) return serve(s,4.2,5.0); if(s<6.1) return toNet(s,5.2,6.1); return volley(s,6.2,7.0); };
    const b=f(Math.min(T,7.0)); if(b){ bshow=T<7.6?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(Math.max(4.2,T-1.2),Math.min(T,7.0),f))); $('trail').setAttribute('opacity',0.8); }
    const ko=ease(seg(T,4.6,5.8)); ours=[[2.7,12.6],[lerp(7.4,7.0,ko),lerp(19.4,17.6,ko)]];
    if(T>7.0){ const q=P(2.7,12.6); $('okb').setAttribute('transform','translate('+q[0]+','+q[1]+') scale(0)'); }
  } else if(T<19.2){ // vos: subís un paso detrás; globo cruzado, bandeja y a la red
    $('marg').setAttribute('opacity',0.55*fade(T,11.4,15.0,.4));
    const f=function(s){ if(s<11.7) return null; if(s<12.5) return serve(s,11.7,12.5); if(s<14.3) return lob(s,12.8,14.3); return band(s,14.4,15.2); };
    const b=f(Math.min(T,15.2)); if(b){ bshow=T<15.7?1:0; ballAt(b[0],b[1],b[2],bshow); $('trail').setAttribute('d',pathOf(pts(Math.max(11.7,T-1.4),Math.min(T,15.2),f))); $('trail').setAttribute('opacity',0.8); }
    const ko=ease(seg(T,12.0,13.4)); let sx=lerp(7.4,7.0,ko), sy=lerp(19.4,13.2,ko);
    const kn=ease(seg(T,15.2,16.2)); sy=lerp(sy,12.4,kn);
    ours=[[2.7,12.6],[sx,sy]];
    if(T>15.2){ const q=P(5,6.2); $('okb').setAttribute('transform','translate('+q[0]+','+q[1]+') scale('+(0.6+0.6*seg(T,15.2,15.5))+')'); $('okb').setAttribute('opacity',fade(T,15.2,16.8,.2)); }
  } else { ours=[[2.7,12.6],[7.0,12.4]]; }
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
    base.NOMBRE = "tactica-sur-6-saque"
    base.HTML, base.BODY, base.JS = HTML, BODY, JS
    base.main()
