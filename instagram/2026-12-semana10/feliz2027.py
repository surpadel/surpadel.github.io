"""Historia 1080x1920 "Feliz 2027" (1/1/2027), de marca: estadio de noche, escudo, Cruz del Sur sutil.
Uso: FONTS_DIR=... python3 instagram/2026-12-semana10/feliz2027.py"""
import pathlib
AQUI = pathlib.Path(__file__).resolve().parent
src = (AQUI.parent / "2026-11-mexico/mexico_sin_galan.py").read_text()
ns = {"__file__": str(AQUI / "feliz2027.py"), "__name__": "base"}
exec(src.split("with sync_playwright()")[0], ns)
bg, STARS, BRAND, CSS, gen = ns["bg"], ns["STARS"], ns["BRAND"], ns["CSS"], ns["gen"]
import os
logo = gen.b64(pathlib.Path(os.environ["LOGO_PNG"]))
CSS += """.metal{padding:0 24px}.gold{padding:0 14px}
.logo{width:330px;height:330px;margin-top:70px;filter:drop-shadow(0 10px 40px rgba(116,180,232,.45))}
.cruz{position:absolute;left:110px;top:300px;opacity:.55}.cruz i{position:absolute;color:#74b4e8;font-style:normal}
.msg{margin-top:56px;font-size:40px;font-weight:600;text-align:center;line-height:1.35;color:#eaf2fb}
.msg b{color:#f2b21c}"""
CRUZ = ('<div class=cruz><i style="left:0;top:0;font-size:30px">✦</i><i style="left:70px;top:120px;font-size:24px">✦</i>'
        '<i style="left:-40px;top:150px;font-size:22px">✦</i><i style="left:20px;top:250px;font-size:28px">✦</i><i style="left:45px;top:180px;font-size:14px">✦</i></div>')
body = f"""<div class=bgimg style="background:{bg('fondo-40-final-azul-fuegos.jpg')}"></div><div class=shade></div>{CRUZ}
<div class=wrap style="padding:170px 80px 150px">
 <div class=strip><div class=a>1/1</div><div class=b>Sur Padel</div></div>
 <img class=logo src="data:image/png;base64,{logo}">
 <div class=metal style="font-size:140px;margin-top:50px">Feliz<br><span class=gold>2027</span></div>
 <div class=msg>Arranca un año nuevo de pádel.<br>Enero abre con la Copa de Verano JPQ.<br><b>Seguinos: el 2027, al día.</b></div>
 <div style="margin-top:auto">{BRAND}</div>
</div>"""
with ns["sync_playwright"]() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.set_content(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body style='width:1080px;height:1920px'>{body}</body></html>")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(AQUI / "feliz-2027.png"))
    b.close()
