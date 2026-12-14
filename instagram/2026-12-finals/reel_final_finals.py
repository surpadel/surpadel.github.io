"""Reel Finals Barcelona final (13/12): Augsburger/Lebrón campeones 7/5 6/7 7/6 ante Tapia/Coello.
Reusa instagram/2026-11-dubai/reel_dia3.py (reel_final.py). Uso: FONTS_DIR=... python3 reel_final_finals.py salida.mp4"""
import pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "2026-11-dubai"))
import reel_dia3 as D  # noqa: E402
R, sb = D.R, D.sb

# rotación de tomas: semis usó focos + cámara de TV; confeti para campeones
R.TOMA_A, R.TOMA_B, R.CRUCE = "../../banco-tomas/toma08-confeti.mp4", "../../banco-tomas/toma06-cancha-mojada.mp4", 6.6

R.BODY = (
    '<div class="a v1"></div><div class="a v2"></div><div class="a v3"></div>'
    '<div class="a strip"><div class=x>Finals</div><div class=y><span class=dot></span>Final · Domingo</div></div>'
    '<div class="a kick">Barcelona · cierre del año</div>'
    '<div class="a metal t1">Augsburger</div>'
    '<div class="a metal t2"><span class=gold>Maestro</span></div>'
    '<div class="a ttl">Le ganó a<br><span class=gold>los número 1</span></div>'
    + sb("cab s1", "Caballeros · Final", "Augsburger / Lebrón", "Tapia / Coello", [(7, 5), (6, 7), (7, 6)])
    + sb("dam s2", "Damas · Final", "Josemaría / González", "Calvo / Fernández", [(6, 4), (6, 2)]) +
    '<div class="a dato"><b>22 años</b>el más joven en ganar las Finals</div>'
    f'<img class="a logo" src="data:image/png;base64,{R.LOGO}">'
    '<div class="a metal c1">Seguinos<br><span class=gold>en 2027</span></div>'
    '<div class="a c2"><div class=pill>Seguí a <span>@surpadelstore</span></div></div>'
    '<div class="a c3">PÁDEL DE ACÁ, AL DÍA</div>'
    + R.cruz()
)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        R.cuadros(tmp)
        R.montar(tmp, pathlib.Path(sys.argv[1]).resolve())
    print(sys.argv[1])
