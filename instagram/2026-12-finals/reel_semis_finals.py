"""Reel Finals Barcelona semis (12/12): Tapia/Coello vs Augsburger/Lebrón en la final.
Reusa instagram/2026-11-dubai/reel_dia3.py (reel_final.py). Uso: FONTS_DIR=... python3 reel_semis_finals.py salida.mp4"""
import pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "2026-11-dubai"))
import reel_dia3 as D  # noqa: E402
R, sb = D.R, D.sb

# rotación de tomas: la previa de las Finals usó túnel + público + red
R.TOMA_A, R.TOMA_B, R.CRUCE = "../../banco-tomas/toma05-focos.mp4", "../../banco-tomas/toma09-camara-tv.mp4", 6.6

R.BODY = (
    '<div class="a v1"></div><div class="a v2"></div><div class="a v3"></div>'
    '<div class="a strip"><div class=x>Finals</div><div class=y><span class=dot></span>Semis · Sábado</div></div>'
    '<div class="a kick">Barcelona · récord de público</div>'
    '<div class="a metal t1">Final</div>'
    '<div class="a metal t2"><span class=gold>con sello argentino</span></div>'
    '<div class="a ttl">Tapia vs<br><span class=gold>Augsburger</span></div>'
    + sb("cab s1", "Caballeros · Semis", "Tapia / Coello", "Stupaczuk / Sanz", [(7, 5), (3, 6), (7, 5)])
    + sb("cab s2", "Caballeros · Semis", "Augsburger / Lebrón", "Chingotto / Galán", [(4, 6), (6, 4), (6, 2)]) +
    '<div class="a dato"><b>3</b>bolas de partido salvaron Tapia y Coello ante Stupaczuk y Sanz</div>'
    f'<img class="a logo" src="data:image/png;base64,{R.LOGO}">'
    '<div class="a metal c1">Seguinos<br><span class=gold>en la final</span></div>'
    '<div class="a c2"><div class=pill>Seguí a <span>@surpadelstore</span></div></div>'
    '<div class="a c3">DOMINGO · FINAL</div>'
    + R.cruz()
)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        R.cuadros(tmp)
        R.montar(tmp, pathlib.Path(sys.argv[1]).resolve())
    print(sys.argv[1])
