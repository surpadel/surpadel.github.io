"""Reel "Manu, al pádel" (plan 28/12–3/1, con vista previa; sale solo con OK de Nico).

Sin voz (USD 0): reusa reel_previa.py del Mexico Major con audio mudo, placas sobre tomas
del banco (público, estadio, cámara de TV). Datos: Ginóbili y Gastón Remy, nuevos promotores
del P1 de Buenos Aires desde 2027 (acuerdo de varias temporadas); producción de Martín Jaite
(Alma Producciones, 27 años con el Argentina Open); 10 al 16/5/2027 en el Parque Roca.
Fuentes: Gulf Times y Sitio Andino, 22/12/2026 (anuncio de Premier Padel y FIP).
Uso: FONTS_DIR=... LOGO_PNG=... python3 reel_ginobili.py [salida.mp4]
"""
import os, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "2026-11-mexico"))
import reel_previa as R

BANCO = R.RAIZ / "instagram/banco-tomas"
R.TOMAS = [BANCO / "toma04-publico.mp4", R.RAIZ / "instagram/2026-11-mundial/reel/toma2-estadio-hq.mp4", BANCO / "toma09-camara-tv.mp4"]
R.VOZ = pathlib.Path(tempfile.mkdtemp()) / "mudo.mp3"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "18.6",
                "-c:a", "libmp3lame", str(R.VOZ)], check=True)
R.SALIDA = AQUI / "reel-ginobili.mp4"
R.AQUI = AQUI
R.VOZ_INICIO = 0.0

STRIP = '<div class=strip><div class=a>NOTICIA</div><div class=b><span class=dot></span>Pádel de acá · Buenos Aires</div></div>'
PLACAS = [
    (0.3, 3.6, STRIP + '<div class="c kick" style="top:600px">Bombazo para el pádel argentino</div>'
                      '<div class="c metal" style="top:680px;font-size:200px">Manu,<br><span class=gold>al pádel</span></div>'),
    (3.6, 7.6, STRIP + '<div class=card style="top:600px"><div class=k>Desde 2027</div>'
                      '<div class=v>Ginóbili<br><span class=gold>organiza</span></div>'
                      '<div class=n>el P1 de Buenos Aires</div></div>'),
    (7.6, 11.6, STRIP + '<div class=card style="top:600px"><div class=k>A la cabeza de la producción</div>'
                       '<div class=v>Martín<br><span class=gold>Jaite</span></div>'
                       '<div class=n>27 años con el Argentina Open</div></div>'),
    (11.6, 15.6, STRIP + '<div class=card style="top:600px"><div class=k>Agendalo</div>'
                        '<div class=v>Parque<br><span class=gold>Roca</span></div>'
                        '<div class=n>Del 10 al 16 de mayo</div></div>'),
]
LOGO_HTML = ('<div class=c style="top:560px"><img class=logo src="data:image/png;base64,LOGO"><br>'
             '<span class=handle>@surpadelstore</span></div>'
             '<div class="c kick" style="top:1240px">Seguinos: el P1, al día</div>')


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
                (AQUI / f"muestra-ginobili-{i}.png").write_bytes(f.read_bytes())
        b.close()
    return capas


R.tiempos = tiempos
R.render = render

if __name__ == "__main__":
    R.main(sys.argv[1] if len(sys.argv) > 1 else R.SALIDA)
