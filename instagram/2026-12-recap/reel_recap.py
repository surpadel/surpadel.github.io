"""Reel "El 2026 del pádel argentino" (sáb 19/12, plan 14–20/12, OK de Nico el 19/12).

Reusa reel_previa.py del Mexico Major: tomas del banco, placas con código, subtítulos y
locución de ElevenLabs (Agustín, eleven_v4) con los tiempos exactos de las palabras.
Placa de Lamperti con una foto real que pasó Nico (lamperti-foto1).
Uso: FONTS_DIR=... LOGO_PNG=... VOZ_URL=... python3 reel_recap.py [salida.mp4]
"""
import os, pathlib, sys
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "2026-11-mexico"))
import reel_previa as R

BANCO = R.RAIZ / "instagram/banco-tomas"
R.TOMAS = [R.RAIZ / "instagram/2026-11-mundial/reel/toma2-estadio-hq.mp4", BANCO / "toma04-publico.mp4", BANCO / "toma08-confeti.mp4"]
R.VOZ = AQUI / "recap-voz.mp3"
R.VOZ_URL = os.environ.get("VOZ_URL", "https://elevenlabsusercontent.com/database/workspace/616874bc8ff04f49a33e0fd2b53295f7/content_generation/ol8S1779o4drpZMsblVa/dPTQ1NLLTME08dSL5l9i/content.mp3?response-content-disposition=attachment%3B%20filename%3D%22ElevenLabs_audio_elevenlabs-v4_%5Benergetic%5D%20Asi_2026-12-19T13%3A49%3A02.mp3%22%3B%20filename%2A%3DUTF-8%27%27ElevenLabs_audio_elevenlabs-v4_%255Benergetic%255D%2520As%25C3%25AD_2026-12-19T13%253A49%253A02.mp3&Expires=1797861600&KeyName=assets-cdn-key-1&Signature=rf8v_pqQlIH7UBNDlqrqjxRPpwE=")
R.SALIDA = AQUI / "reel-recap-2026.mp4"
R.AQUI = AQUI
R.UNIDADES = ["Así fue el 2026 del pádel argentino.", "En el Mundial de Doha,",
              "Argentina jugó las dos finales y se trajo dos platas.",
              "Tapia y Coello ganaron los cuatro Majors:", "la primera pareja en lograrlo en un mismo año.",
              "En las Finals, Augsburger le ganó la final a Tapia,", "y con 22 años es el campeón más joven.",
              "Y Miguel Lamperti se despidió del circuito.", "¡Gracias por tanto, Miguelito!",
              "En 2027, seguilo con Sur Padel."]
BORDES = [(0.2, 2.88), (3.04, 4.24), (4.52, 7.84), (8.0, 10.48), (10.56, 13.36), (13.4, 16.24),
          (16.32, 19.44), (19.48, 21.92), (21.97, 24.0), (24.08, 26.88)]

R.CSS += """.card .v{font-size:104px}
.foto{width:300px;height:360px;object-fit:cover;object-position:50% 25%;border-radius:20px;border:4px solid #f2b21c;
 box-shadow:0 16px 40px rgba(0,0,0,.7);display:block;margin:0 auto 26px}"""
FOTO = "data:image/jpeg;base64," + R.b64(R.RAIZ / "instagram/2026-11-mexico/lamperti/lamperti-foto1.jpg")
STRIP = '<div class=strip><div class=a>Resumen</div><div class=b><span class=dot></span>Pádel argentino · 2026</div></div>'
# (unidades que cubre, html)
PLACAS = [
    ([0], STRIP + '<div class="c kick" style="top:600px">Así fue el año</div>'
               '<div class="c metal" style="top:680px;font-size:200px">El 2026<br><span class=gold>argentino</span></div>'),
    ([1, 2], STRIP + '<div class=card style="top:600px"><div class=k>Mundial de Doha</div>'
                  '<div class=v>Dos finales,<br><span class=gold>dos platas</span></div>'
                  '<div class=n>Caballeros y damas, subcampeones</div></div>'),
    ([3, 4], STRIP + '<div class=card style="top:600px"><div class=k>Tapia y Coello</div>'
                  '<div class=v><span class=gold>4 de 4</span><br>Majors</div>'
                  '<div class=n>La primera pareja en ganarlos en un año</div></div>'),
    ([5, 6], STRIP + '<div class=card style="top:600px"><div class=k>Finals de Barcelona</div>'
                  '<div class=v><span class=gold>Augsburger,</span><br>Maestro</div>'
                  '<div class=n>22 años: el campeón más joven</div></div>'),
    ([7, 8], STRIP + '<div class=card style="top:420px;text-align:center"><img class=foto src="' + FOTO + '">'
                  '<div class=k>Adiós al circuito</div>'
                  '<div class=v>Gracias,<br><span class=gold>Miguelito</span></div></div>'),
]
LOGO_HTML = ('<div class=c style="top:560px"><img class=logo src="data:image/png;base64,LOGO"><br>'
             '<span class=handle>@surpadelstore</span></div>'
             '<div class="c kick" style="top:1240px">Seguinos: el 2027, al día</div>')


def tiempos(voz):
    return BORDES, max(R.dur(voz), 26.9)


def render(tmp, U, DUR):
    logo = R.b64(R.LOGO)
    v = R.VOZ_INICIO
    ventanas = []
    for k, (idx, html) in enumerate(PLACAS):
        a = 0.3 if k == 0 else U[idx[0]][0] + v - 0.1
        z = U[idx[-1]][1] + v + 0.05
        ventanas.append((a, z, html))
    ventanas.append((U[9][0] + v - 0.05, DUR, LOGO_HTML))
    capas = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for i, (a, z, html) in enumerate(ventanas):
            pg.set_content(f"<html><head><meta charset=utf-8><style>{R.CSS}</style></head><body>{html.replace('LOGO', logo)}</body></html>")
            pg.wait_for_timeout(250)
            f = tmp / f"placa{i}.png"; pg.screenshot(path=str(f), omit_background=True); capas.append((a, z, f, 0.25))
        for i, ((a, z), t) in enumerate(zip(U, R.UNIDADES)):
            if i == 9:
                continue  # el cierre ya lo dice la placa del logo
            pg.set_content(f"<html><head><meta charset=utf-8><style>{R.CSS}</style></head><body><div class=sub><span>{t}</span></div></body></html>")
            pg.wait_for_timeout(100)
            f = tmp / f"sub{i}.png"; pg.screenshot(path=str(f), omit_background=True)
            capas.append((a + v, z + v + 0.1, f, 0.08))
        if os.environ.get("MUESTRA"):
            for i in range(len(ventanas)):
                (AQUI / f"muestra-placa{i}.png").write_bytes((tmp / f"placa{i}.png").read_bytes())
        b.close()
    return capas


R.tiempos = tiempos
R.render = render

if __name__ == "__main__":
    R.main(sys.argv[1] if len(sys.argv) > 1 else R.SALIDA)
