"""Reel Mexico Major final (30/11): Tapia/Coello campeones 6/2 4/6 6/3 ante Jofre/Esbrí, cuatro de cuatro Majors.
Damas: Josemaría/B. González 6/4 6/3 a Calvo/Fernández. Fuentes: Marca y padel-magazine (1/12).
Reusa instagram/2026-11-dubai/reel_dia3.py. Uso: FONTS_DIR=... python3 reel_final_mexico.py salida.mp4"""
import pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "2026-11-dubai"))
import reel_dia3 as D  # noqa: E402
R, sb = D.R, D.sb

# rotación: el reel de Premier anterior (Lamperti) usó público; confeti para campeones + estadio
R.TOMA_A, R.TOMA_B, R.CRUCE = "../../banco-tomas/toma08-confeti.mp4", "toma2-estadio-hq.mp4", 6.6

R.BODY = (
    '<div class="a v1"></div><div class="a v2"></div><div class="a v3"></div>'
    '<div class="a strip"><div class=x>Mexico Major</div><div class=y><span class=dot></span>Final · Lunes</div></div>'
    '<div class="a kick">Último Major del año</div>'
    '<div class="a metal t1">Tapia y Coello</div>'
    '<div class="a metal t2"><span class=gold>cuatro de cuatro</span></div>'
    '<div class="a ttl">Pleno<br><span class=gold>histórico</span></div>'
    + sb("cab s1", "Caballeros · Final", "Tapia / Coello", "Jofre / Esbrí", [(6, 2), (4, 6), (6, 3)])
    + sb("dam s2", "Damas · Final", "Josemaría / González", "Calvo / Fernández", [(6, 4), (6, 3)]) +
    '<div class="a dato"><b>1.ª pareja</b>en ganar los cuatro Majors en un año. Título 14 de 2026</div>'
    f'<img class="a logo" src="data:image/png;base64,{R.LOGO}">'
    '<div class="a metal c1">Seguinos<br><span class=gold>en las Finals</span></div>'
    '<div class="a c2"><div class=pill>Seguí a <span>@surpadelstore</span></div></div>'
    '<div class="a c3">BARCELONA · 10 AL 13/12</div>'
    + R.cruz()
)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        R.cuadros(tmp)
        R.montar(tmp, pathlib.Path(sys.argv[1]).resolve())
    print(sys.argv[1])
