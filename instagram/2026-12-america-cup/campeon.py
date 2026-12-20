"""Historia de resultado: Argentina campeona de la America Padel Cup 2026 (final vs Brasil, 17 al 19/12).
Uso: FONTS_DIR=... LOGO_PNG=... python3 instagram/2026-12-america-cup/campeon.py
Datos: posteos de @padel_apa del 18 y 19/12/2026 (3-3 el viernes, 4-3 y 5-3 el sábado)."""
import pathlib, sys
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "2026-11-mundial"))
import formaciones as F  # noqa: E402
from formaciones import premier  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

BR = ('<svg class=flag viewBox="0 0 96 64"><rect width="96" height="64" fill="#009b3a"/>'
      '<path d="M48 7 L88 32 L48 57 L8 32 Z" fill="#fedf00"/><circle cx="48" cy="32" r="14" fill="#002776"/>'
      '<path d="M35 28 Q50 26 61 37" stroke="#fff" stroke-width="3" fill="none"/></svg>')
PASOS = [("Jueves y viernes", "3-3: la serie llegó pareja al último día"),
         ("Sábado", "Los pibes pusieron el 4-3"),
         ("Sábado", "Las pibas sellaron el 5-3 y la copa")]

t = premier.T["azul"]
css = premier.base_css(t, 1080, 1920, F.FONDO) + f"""
.wrap{{padding:150px 70px 120px}}
.flag{{position:relative;flex:none;width:130px;height:86px;border-radius:8px;box-shadow:0 0 0 2px rgba(255,255,255,.3)}}
.sc{{display:flex;align-items:center;justify-content:center;gap:40px;margin-top:40px}}
.side{{display:flex;flex-direction:column;align-items:center;gap:14px;font-family:BC;font-style:italic;font-weight:800;font-size:50px;text-transform:uppercase;width:260px}}
.n{{font-family:BC;font-style:italic;font-weight:800;font-size:200px;line-height:1;width:150px;text-align:center}}
.n.w{{color:{t['acc']}}} .n.l{{color:#9fb3cc}}
.dash{{font-family:BC;font-weight:800;font-size:120px;color:#dfe9f5}}
.sub{{margin-top:22px;font-size:36px;color:#dfe9f5;text-align:center}}
.card{{width:100%;margin-top:40px;background:rgba(11,29,54,.84);border:2px solid {t['acc']}55;border-radius:22px;overflow:hidden}}
.hd{{padding:12px 30px;background:linear-gradient(90deg,{t['court2']},{t['court']})}}
.hd b{{font-family:BC;font-style:italic;font-weight:800;font-size:46px;text-transform:uppercase}}
.ln{{font-size:35px;padding:10px 30px;color:#eaf2fb;font-weight:600}}
.ln:nth-child(2){{padding-top:20px}} .ln:last-child{{padding-bottom:22px}}
.ln span{{color:{t['acc']};font-weight:700;display:block;font-size:30px;text-transform:uppercase;letter-spacing:1px}}
.dato{{margin-top:34px;padding:24px 30px;border-left:8px solid {t['acc']};background:rgba(11,29,54,.7);border-radius:12px;font-size:38px;color:#fff;font-weight:600}}
.dato b{{color:{t['acc']}}}
"""
lineas = "".join(f'<div class=ln><span>{d}</span>{x}</div>' for d, x in PASOS)
body = ('<div class=strip><div class=a>Final</div><div class=b>America Padel Cup</div></div>'
        '<div class=metal style="font-size:118px;margin-top:36px">Argentina, <span class=gold>bicampeona</span></div>'
        f'<div class=sc><div class=side>{F.bandera("ar")}Argentina</div><div class="n w">5</div><div class=dash>-</div>'
        f'<div class="n l">3</div><div class=side>{BR}Brasil</div></div>'
        '<div class=sub>Premium APA Center · Tortuguitas</div>'
        f'<div class=card><div class=hd><b>Así se ganó</b></div>{lineas}</div>'
        '<div class=dato>Defendió el título de 2025 y <b>la copa se queda en casa</b>.</div>'
        '<div class=foot><div class=cred>Selección <b>@padel_apa</b></div>'
        '<div class=brand>@SURPADELSTORE · SURPADEL.COM.AR</div></div>')
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.set_content(f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{premier.deco(t)}<div class=wrap>{body}</div></body></html>")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(AQUI / "america-cup-campeon.png"))
    b.close()
