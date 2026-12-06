"""Reel previa de las Premier Padel Finals Barcelona (dom 6/12): "Llegan las Finals".

Reusa reel_previa.py del Mexico Major: cambia tomas, voz, subtítulos y placas.
Uso: FONTS_DIR=... LOGO_PNG=... VOZ_URL=... python3 reel_previa_finals.py [salida.mp4]
"""
import os, pathlib, sys
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "2026-11-mexico"))
import reel_previa as R

BANCO = R.RAIZ / "instagram/banco-tomas"
R.TOMAS = [BANCO / "toma07-tunel.mp4", BANCO / "toma04-publico.mp4", R.RAIZ / "instagram/2026-11-mundial/reel/toma3-red-hq.mp4"]
R.VOZ = AQUI / "previa-finals-voz.mp3"
R.VOZ_URL = os.environ.get("VOZ_URL", "https://elevenlabsusercontent.com/database/workspace/616874bc8ff04f49a33e0fd2b53295f7/content_generation/oG5EB1KvUjkMIM09UPv4/w0IHHJo6vVI3ztyiD23i/content.mp3?Expires=1796526000&KeyName=assets-cdn-key-1&Signature=cV50SkbLwO098uAeYMSK-xR7ki8=")
R.SALIDA = AQUI / "reel-previa-finals.mp4"
R.AQUI = AQUI
R.UNIDADES = ["¡Llegan las Finals de Barcelona!", "El último torneo del año.",
              "Tapia y Coello, con los cuatro Majors,", "abren el jueves contra Di Nenno y Paquito.",
              "El viernes, Augsburger y Lebrón contra Arce y Tello,", "y Alfonso y Libaak contra Galán y Chingotto.",
              "Del 10 al 13 de diciembre,", "seguilo con Sur Padel."]
R.CSS += ".card .v{font-size:100px}"
STRIP = '<div class=strip><div class=a>Circuito pro</div><div class=b><span class=dot></span>Barcelona · 10 al 13/12</div></div>'
R.HTML = [
    STRIP + '<div class="c kick" style="top:600px">El último torneo del año</div>'
            '<div class="c metal" style="top:680px;font-size:210px">Llegan las<br><span class=gold>Finals</span></div>',
    STRIP + '<div class=card style="top:600px"><div class=k>Cuartos · Jueves 10</div>'
            '<div class=v><span class=gold>Tapia y Coello</span><br>vs Di Nenno<br>y Paquito</div>'
            '<div class=n>Llegan con los 4 Majors de 2026</div></div>',
    STRIP + '<div class=card style="top:600px"><div class=k>Cuartos · Viernes 11</div>'
            '<div class=v><span class=gold>Augsburger</span><br>y Lebrón<br>vs Arce y Tello</div>'
            '<div class=n>Y Alfonso/Libaak vs Galán/Chingotto</div></div>',
    STRIP + '<div class="c kick" style="top:640px">Palau Sant Jordi</div>'
            '<div class="c metal" style="top:720px;font-size:230px">Del 10<br><span class=gold>al 13/12</span></div>',
    '<div class=c style="top:560px"><img class=logo src="data:image/png;base64,LOGO"><br>'
    '<span class=handle>@surpadelstore</span></div>'
    '<div class="c kick" style="top:1240px">Seguinos: las Finals al día</div>',
]

# Tiempos exactos de cada frase (palabras de ElevenLabs), en vez de buscar silencios.
BORDES = [(0.16, 2.08), (2.24, 3.92), (4.08, 6.2), (6.24, 8.6), (8.64, 11.71), (11.73, 14.56), (14.64, 16.44), (16.48, 18.08)]


def tiempos(voz):
    return BORDES, max(R.dur(voz), 18.1)


R.tiempos = tiempos

if __name__ == "__main__":
    R.main(sys.argv[1] if len(sys.argv) > 1 else R.SALIDA)
