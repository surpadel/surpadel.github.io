"""Feed 1080x1350 (21/12/2026): se estrena el documental 'Bela, el Boss' + vuelta de Bela en la exhibición de Córdoba.
Reusa el estilo de instagram/2026-11-mexico/mexico_sin_galan.py (como parejas.py).
Fuentes: Olé (19/12): documental en ESPN / Disney+ desde el lun 21/12, 230 títulos, 16 años n.º 1.
Marca (20/12): Padel Zone Cup (Córdoba), Bela/Libaak vs Augsburger/Tolito Aguirre; Bela ganó el 1.er set y perdió en 3.
Uso: FONTS_DIR=... python3 instagram/2026-12-semana9/bela.py"""
import pathlib
AQUI = pathlib.Path(__file__).resolve().parent
src = (AQUI.parent / "2026-11-mexico/mexico_sin_galan.py").read_text()
ns = {"__file__": str(AQUI / "bela.py"), "__name__": "base"}
exec(src.split("with sync_playwright()")[0], ns)
bg, STARS, BRAND, CSS = ns["bg"], ns["STARS"], ns["BRAND"], ns["CSS"]
CSS += """.metal{padding:0 24px}.gold{padding:0 14px}
.big{display:flex;gap:18px;width:100%;margin-top:34px}
.stat{flex:1;background:rgba(7,21,40,.86);border:1px solid rgba(255,255,255,.16);border-top:6px solid #f2b21c;padding:18px 10px 20px;text-align:center}
.stat b{display:block;font-family:BC;font-style:italic;font-weight:800;font-size:92px;line-height:1;color:#f2b21c}
.stat span{font-weight:700;font-size:24px;letter-spacing:2px;text-transform:uppercase;color:#dfe9f5}
.card{width:100%;margin-top:30px;background:rgba(7,21,40,.86);border:1px solid rgba(255,255,255,.16);border-left:8px solid #74b4e8;padding:22px 30px}
.card .k{font-weight:700;letter-spacing:4px;font-size:22px;text-transform:uppercase;color:#74b4e8;margin-bottom:8px}
.card .t{font-size:34px;font-weight:600;line-height:1.3}
.card .t em{font-style:normal;color:#f2b21c;font-weight:700}"""
body = f"""<div class=bgimg style="background:{bg('fondo-06-final-spot.jpg')}"></div><div class=shade></div>{STARS}
<div class=wrap style="padding:60px 80px 46px">
 <div class=strip><div class=a>HOY</div><div class=b><span class=live></span>Se estrena el documental</div></div>
 <div class=metal style="font-size:124px;margin-top:40px">Volvió<br><span class=gold>el Jefe</span></div>
 <div class=sub style="margin-top:22px">“Bela, el Boss”: la historia de <b>Fernando Belasteguín</b>,<br>desde hoy en ESPN / Disney+</div>
 <div class=big><div class=stat><b>16</b><span>años n.º 1</span></div><div class=stat><b>230</b><span>títulos</span></div></div>
 <div class=card><div class=k>Y volvió a la cancha</div>
  <div class=t>En la exhibición de Córdoba jugó con <em>Libaak</em> ante <em>Augsburger</em> y <em>Tolito</em>: se llevó el primer set y cayó en el tercero.</div></div>
 <div style="margin-top:auto;display:flex;flex-direction:column;align-items:center;gap:8px">
  <div class=sub style="font-size:29px">¿Lo vas a ver? <b>Etiquetá a tu compañero</b></div>{BRAND}</div>
</div>"""
with ns["sync_playwright"]() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    pg.set_content(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body style='width:1080px;height:1350px'>{body}</body></html>")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(AQUI / "bela-documental.png"))
    b.close()
