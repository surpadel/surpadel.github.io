"""Reel "Se viene el 2027" (dom 27/12 20:00, plan 21–27/12 con OK de Nico el 21/12).

Sin voz (USD 0): reusa reel_previa.py del Mexico Major con un audio mudo, solo placas
sobre tomas del banco (túnel, red, focos). Datos: Copa de Verano JPQ 22–24/1 (OverGrip),
Premier 2027 arranca con el P1 de Abu Dabi 15–21/2 y P1 de Buenos Aires 10–16/5
(ESPN 22/12/2026, Gulf News 24/12/2026).
Uso: FONTS_DIR=... LOGO_PNG=... python3 reel_2027.py [salida.mp4]
"""
import os, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "2026-11-mexico"))
import reel_previa as R

BANCO = R.RAIZ / "instagram/banco-tomas"
R.TOMAS = [BANCO / "toma07-tunel.mp4", R.RAIZ / "instagram/2026-11-mundial/reel/toma3-red-hq.mp4", BANCO / "toma05-focos.mp4"]
R.VOZ = pathlib.Path(tempfile.mkdtemp()) / "mudo.mp3"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "18.6",
                "-c:a", "libmp3lame", str(R.VOZ)], check=True)
R.SALIDA = AQUI / "reel-se-viene-2027.mp4"
R.AQUI = AQUI
R.VOZ_INICIO = 0.0

STRIP = '<div class=strip><div class=a>2027</div><div class=b><span class=dot></span>Pádel de acá · Agenda</div></div>'
# (desde, hasta, html)
PLACAS = [
    (0.3, 3.6, STRIP + '<div class="c kick" style="top:600px">Arranca la temporada</div>'
                      '<div class="c metal" style="top:680px;font-size:200px">Se viene<br><span class=gold>el 2027</span></div>'),
    (3.6, 7.6, STRIP + '<div class=card style="top:600px"><div class=k>Primero, en la zona</div>'
                      '<div class=v>Copa de<br><span class=gold>Verano JPQ</span></div>'
                      '<div class=n>Del 22 al 24 de enero</div></div>'),
    (7.6, 11.6, STRIP + '<div class=card style="top:600px"><div class=k>Premier Padel</div>'
                       '<div class=v>Arranca en<br><span class=gold>Abu Dabi</span></div>'
                       '<div class=n>Del 15 al 21 de febrero</div></div>'),
    (11.6, 15.6, STRIP + '<div class=card style="top:600px"><div class=k>El circuito vuelve a casa</div>'
                        '<div class=v>Buenos Aires<br><span class=gold>P1</span></div>'
                        '<div class=n>Del 10 al 16 de mayo</div></div>'),
]
LOGO_HTML = ('<div class=c style="top:560px"><img class=logo src="data:image/png;base64,LOGO"><br>'
             '<span class=handle>@surpadelstore</span></div>'
             '<div class="c kick" style="top:1240px">Seguinos: el 2027, al día</div>')


def tiempos(voz):
    return [(0, 1)], 17.4


def render(tmp, U, DUR):
    logo = R.b64(R.LOGO)
    ventanas = PLACAS + [(15.6, DUR, LOGO_HTML)]
    capas = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for i, (a, z, html) in enumerate(ventanas):
            pg.set_content(f"<html><head><meta charset=utf-8><style>{R.CSS}</style></head><body>{html.replace('LOGO', logo)}</body></html>")
            pg.wait_for_timeout(250)
            f = tmp / f"placa{i}.png"; pg.screenshot(path=str(f), omit_background=True); capas.append((a, z, f, 0.25))
            if os.environ.get("MUESTRA"):
                (AQUI / f"muestra-2027-{i}.png").write_bytes(f.read_bytes())
        b.close()
    return capas


R.tiempos = tiempos
R.render = render

if __name__ == "__main__":
    R.main(sys.argv[1] if len(sys.argv) > 1 else R.SALIDA)
