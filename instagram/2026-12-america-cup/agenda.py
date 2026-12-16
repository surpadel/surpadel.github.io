"""Historia de agenda: Argentina vs Brasil, final de la America Padel Cup (17 al 19/12/2026).
Uso: FONTS_DIR=... LOGO_PNG=... python3 instagram/2026-12-america-cup/agenda.py
Datos: posteo de @padel_apa del 15/12/2026."""
import pathlib, sys
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "2026-11-mundial"))
import formaciones as F  # noqa: E402
from formaciones import premier  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

BR = ('<svg class=flag viewBox="0 0 96 64"><rect width="96" height="64" fill="#009b3a"/>'
      '<path d="M48 7 L88 32 L48 57 L8 32 Z" fill="#fedf00"/><circle cx="48" cy="32" r="14" fill="#002776"/>'
      '<path d="M35 28 Q50 26 61 37" stroke="#fff" stroke-width="3" fill="none"/></svg>')
DIAS = [("Jueves 17", ["Sub 18 femenino", "Sub 18 masculino", "Máxima femenino"]),
        ("Viernes 18", ["Máxima mixtos", "Sub 18 femenino", "Máxima masculino"]),
        ("Sábado 19", ["Sub 18 masculino", "Máxima femenino", "Máxima masculino"])]

t = premier.T["azul"]
css = premier.base_css(t, 1080, 1920, F.FONDO) + f"""
.wrap{{padding:150px 70px 120px}}
.flag{{position:relative;flex:none;width:120px;height:80px;border-radius:8px;box-shadow:0 0 0 2px rgba(255,255,255,.3)}}
.vs{{display:flex;align-items:center;justify-content:center;gap:56px;margin-top:34px}}
.side{{display:flex;flex-direction:column;align-items:center;gap:14px;font-family:BC;font-style:italic;font-weight:800;font-size:54px;text-transform:uppercase;width:300px}}
.x{{font-family:BC;font-style:italic;font-weight:800;font-size:64px;color:{t['acc']}}}
.sub{{margin-top:18px;font-size:36px;color:#dfe9f5;text-align:center}}
.card{{width:100%;margin-top:28px;background:rgba(11,29,54,.84);border:2px solid {t['acc']}55;border-radius:22px;overflow:hidden}}
.hd{{display:flex;justify-content:space-between;align-items:center;padding:12px 30px;background:linear-gradient(90deg,{t['court2']},{t['court']})}}
.hd b{{font-family:BC;font-style:italic;font-weight:800;font-size:46px;text-transform:uppercase}}
.hd i{{font-family:BC;font-style:italic;font-weight:800;font-size:40px;color:{t['hot']}}}
.ln{{font-size:35px;padding:9px 30px;color:#eaf2fb;font-weight:600}}
.ln:nth-child(2){{padding-top:18px}} .ln:last-child{{padding-bottom:20px}}
.ln span{{color:{t['acc']};font-weight:700;display:inline-block;width:38px}}
"""
cards = "".join(f'<div class=card><div class=hd><b>{d}</b><i>Desde las 17 h</i></div>'
                + "".join(f'<div class=ln><span>{i}</span>{p}</div>' for i, p in enumerate(ps, 1)) + '</div>'
                for d, ps in DIAS)
body = ('<div class=strip><div class=a>Final</div><div class=b>America Padel Cup</div></div>'
        '<div class=metal style="font-size:112px;margin-top:36px">La final, <span class=gold>en casa</span></div>'
        f'<div class=vs><div class=side>{F.bandera("ar")}Argentina</div><div class=x>vs</div><div class=side>{BR}Brasil</div></div>'
        f'<div class=sub>Premium APA Center · Buenos Aires</div>{cards}'
        '<div class=foot><div class=cred>9 partidos, 9 puntos · Selección <b>@padel_apa</b></div>'
        '<div class=brand>@SURPADELSTORE · SURPADEL.COM.AR</div></div>')
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.set_content(f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{premier.deco(t)}<div class=wrap>{body}</div></body></html>")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(AQUI / "america-cup-agenda.png"))
    b.close()
