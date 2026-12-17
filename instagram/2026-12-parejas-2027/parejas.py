"""Feed 1080x1350: argentinos del Premier y sus parejas para 2027 (16/12/2026).
Reusa el estilo de instagram/2026-11-mexico/mexico_sin_galan.py.
Uso: FONTS_DIR=... python3 instagram/2026-12-parejas-2027/parejas.py
Fuentes: padeladdict (15/12), padelreview y Radio Mitre (16/12)."""
import pathlib
AQUI = pathlib.Path(__file__).resolve().parent
src = (AQUI.parent / "2026-11-mexico/mexico_sin_galan.py").read_text()
ns = {"__file__": str(AQUI / "parejas.py"), "__name__": "base"}
exec(src.split("with sync_playwright()")[0], ns)
bg, STARS, BRAND, CSS = ns["bg"], ns["STARS"], ns["BRAND"], ns["CSS"]
CSS += """.metal{padding:0 24px}.gold{padding:0 14px}.seed{height:92px}.seed .p{font-size:50px;padding-left:30px}.seed.new{border-left-color:#74b4e8}
.tag{font-weight:700;font-size:22px;letter-spacing:2px;text-transform:uppercase;color:#071528;background:#74b4e8;padding:6px 14px;margin-right:24px}"""


def fila(h, nueva=False):
    return f'<div class="seed {"new" if nueva else ""}"><div class=p>{h}</div>' + ('<div class=tag>Nueva</div>' if nueva else '') + '</div>'


siguen = "".join(map(fila, ["<em>Tapia</em> / Coello", "<em>Chingotto</em> / Galán", "<em>Augsburger</em> / Lebrón",
                            "<em>Stupaczuk</em> / Sanz", "<em>Di Nenno</em> / Navarro", "<em>Alfonso</em> / <em>Libaak</em>"]))
body = f"""<div class=bgimg style="background:{bg('fondo-03-cesped-linea.jpg')}"></div><div class=shade></div>{STARS}
<div class=wrap style="padding:60px 80px 46px">
 <div class=strip><div class=a>CIRCUITO 2027</div><div class=b>Parejas · Caballeros</div></div>
 <div class=metal style="font-size:104px;margin-top:34px">¿Con quién juegan<br><span class=gold>los nuestros?</span></div>
 <div class=lab style="margin-top:34px">Siguen juntos · <span style="color:#fff">en celeste, los argentinos</span></div>
 <div style="width:100%;display:flex;flex-direction:column;gap:10px">{siguen}</div>
 <div class=lab style="margin-top:26px">Cambia de compañero</div>
 {fila("<em>Arce</em> / Leal", True)}
 <div style="margin-top:auto;display:flex;flex-direction:column;align-items:center;gap:8px">
  <div class=sub style="font-size:29px">¿Qué pareja te ilusiona más? <b>Te leemos</b></div>{BRAND}</div>
</div>"""
with ns["sync_playwright"]() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    pg.set_content(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body style='width:1080px;height:1350px'>{body}</body></html>")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(AQUI / "parejas-2027.png"))
    b.close()
